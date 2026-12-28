import { Injectable, OnModuleInit } from '@nestjs/common';
import {
  ACHIEVEMENTS,
  ACHIEVEMENT_COINS,
  AchievementDef,
  AchievementStats,
  achievementProgress,
  achievementReward,
  languageOfSlug,
  longestStreak,
  masteryOf,
  newlyUnlocked,
} from '@koto/learning-engine';
import { hasArabic, hasHangul, languageOfLevel, type AchievementCheckDto, type AchievementDto, type AchievementsDto } from '@koto/shared';
import { ReadingService } from '../reading/reading.service';
import { Prisma } from '@prisma/client';
import { PrismaService } from '../common/prisma.service';
import { ClockService } from '../common/clock.service';
import { toCardState } from '../learning/card-mapper';

@Injectable()
export class AchievementsService implements OnModuleInit {
  constructor(private prisma: PrismaService, private clock: ClockService, private reading: ReadingService) {}

  /** Le catalogue vit dans le moteur ; la table sert de référence pour les clés étrangères. */
  async onModuleInit() {
    try {
      for (const d of ACHIEVEMENTS) {
        await this.prisma.achievement.upsert({
          where: { slug: d.slug },
          create: { slug: d.slug, title: d.title, description: d.description, rarity: d.rarity },
          update: { title: d.title, description: d.description, rarity: d.rarity },
        });
      }
    } catch {
      // Base indisponible au démarrage : la synchronisation sera refaite à la première vérification.
    }
  }

  /** Statistiques agrégées, toutes recalculées depuis la base (aucune valeur fournie par le client). */
  async stats(userId: string): Promise<AchievementStats> {
    const now = this.clock.now();
    const [lessons, activity, cards, bosses, examsTaken, examsPassed, games, items, placement, koBosses, topikPassed, chapters, jaBosses, jlptPassed] = await Promise.all([
      this.prisma.userLessonProgress.count({ where: { userId, status: 'completed' } }),
      this.prisma.dailyActivity.findMany({ where: { userId }, select: { dateKey: true, total: true, correct: true, reviews: true, bestCombo: true, perfectLessons: true } }),
      this.prisma.reviewCard.findMany({ where: { userId }, include: { item: { select: { kind: true, front: true } } } }),
      this.prisma.bossResult.count({ where: { userId, firstVictoryAt: { not: null } } }),
      this.prisma.examAttempt.count({ where: { userId, finishedAt: { not: null } } }),
      this.prisma.examAttempt.count({ where: { userId, passed: true } }),
      this.prisma.gameResult.findMany({ where: { userId }, select: { plays: true, bestScore: true } }),
      this.prisma.inventoryItem.count({ where: { userId } }),
      this.prisma.learningSession.count({ where: { userId, kind: 'placement', endedAt: { not: null } } }),
      this.prisma.bossResult.count({ where: { userId, firstVictoryAt: { not: null }, worldSlug: { startsWith: 'topik' } } }),
      this.prisma.examAttempt.count({ where: { userId, passed: true, exam: { slug: { startsWith: 'topik' } } } }),
      this.prisma.readingLog.findMany({ where: { userId }, select: { chapter: true } }),
      this.prisma.bossResult.findMany({ where: { userId, firstVictoryAt: { not: null } }, select: { worldSlug: true } }),
      this.prisma.examAttempt.findMany({ where: { userId, passed: true }, select: { exam: { select: { slug: true } } } }),
    ]);
    const bossesIn = (lang: 'ja' | 'en' | 'zh' | 'es' | 'de' | 'ar' | 'fr') => jaBosses.filter((b) => languageOfSlug(b.worldSlug) === lang).length;
    const passedIn = (lang: 'ja' | 'en' | 'zh' | 'es' | 'de' | 'ar' | 'fr') => jlptPassed.filter((e) => languageOfSlug(e.exam.slug) === lang).length;
    const enChapters = this.reading.chapterSlugs('en');
    const jaChapters = this.reading.chapterSlugs('ja');
    const koChapters = this.reading.chapterSlugs('ko');
    const zhChapters = this.reading.chapterSlugs('zh');
    const esChapters = this.reading.chapterSlugs('es');
    const deChapters = this.reading.chapterSlugs('de');
    const arChapters = this.reading.chapterSlugs('ar');
    const frChapters = this.reading.chapterSlugs('fr');
    let masteredItems = 0;
    let masteredKanji = 0;
    let masteredHangul = 0;
    let masteredKana = 0;
    let masteredArabic = 0;
    for (const c of cards) {
      if (masteryOf(toCardState(c), now) !== 'mastered') continue;
      masteredItems++;
      if (c.item.kind === 'kanji') masteredKanji++;
      if (c.item.kind === 'kana' && hasHangul(c.item.front)) masteredHangul++;
      else if (c.item.kind === 'kana' && hasArabic(c.item.front)) masteredArabic++;
      else if (c.item.kind === 'kana') masteredKana++;
    }
    return {
      lessonsCompleted: lessons,
      perfectLessons: activity.reduce((n, d) => n + d.perfectLessons, 0),
      bestStreak: longestStreak(activity.filter((d) => d.total > 0).map((d) => d.dateKey)),
      correctAnswers: activity.reduce((n, d) => n + d.correct, 0),
      reviewsDone: activity.reduce((n, d) => n + d.reviews, 0),
      bestCombo: activity.reduce((n, d) => Math.max(n, d.bestCombo), 0),
      masteredItems,
      masteredKanji,
      bossesDefeated: bosses,
      examsTaken,
      examsPassed,
      gamesPlayed: games.reduce((n, g) => n + g.plays, 0),
      bestGameScore: games.reduce((n, g) => Math.max(n, g.bestScore), 0),
      itemsCollected: items,
      placementDone: placement > 0 ? 1 : 0,
      masteredKana,
      japaneseBosses: bossesIn('ja'),
      jlptPassed: passedIn('ja'),
      japaneseChapters: chapters.filter((r) => jaChapters.has(r.chapter)).length,
      masteredHangul,
      koreanBosses: koBosses,
      topikPassed,
      koreanChapters: chapters.filter((r) => koChapters.has(r.chapter)).length,
      englishBosses: bossesIn('en'),
      toeicPassed: passedIn('en'),
      englishChapters: chapters.filter((r) => enChapters.has(r.chapter)).length,
      chineseBosses: bossesIn('zh'),
      hskPassed: passedIn('zh'),
      chineseChapters: chapters.filter((r) => zhChapters.has(r.chapter)).length,
      spanishBosses: bossesIn('es'),
      delePassed: passedIn('es'),
      spanishChapters: chapters.filter((r) => esChapters.has(r.chapter)).length,
      germanBosses: bossesIn('de'),
      goethePassed: passedIn('de'),
      germanChapters: chapters.filter((r) => deChapters.has(r.chapter)).length,
      masteredArabic,
      arabicBosses: bossesIn('ar'),
      cimaPassed: passedIn('ar'),
      arabicChapters: chapters.filter((r) => arChapters.has(r.chapter)).length,
      frenchBosses: bossesIn('fr'),
      delfPassed: passedIn('fr'),
      frenchChapters: chapters.filter((r) => frChapters.has(r.chapter)).length,
    };
  }

  private async unlockedMap(userId: string) {
    const rows = await this.prisma.userAchievement.findMany({ where: { userId }, include: { achievement: { select: { slug: true } } } });
    return new Map(rows.map((r) => [r.achievement.slug, r.unlockedAt]));
  }

  private toDto(def: AchievementDef, value: number, unlocked: boolean, at: Date | null): AchievementDto {
    return {
      slug: def.slug, title: def.title, description: def.description, glyph: def.glyph, category: def.category, rarity: def.rarity,
      value, target: def.target, unlocked, unlockedAt: at?.toISOString() ?? null, coins: ACHIEVEMENT_COINS[def.rarity],
    };
  }

  async list(userId: string): Promise<AchievementsDto> {
    const [stats, done, prefs] = await Promise.all([this.stats(userId), this.unlockedMap(userId), this.prisma.userPreferences.findUnique({ where: { userId }, select: { targetLevel: true } })]);
    const progress = achievementProgress(stats, done.keys(), languageOfLevel(prefs?.targetLevel));
    return {
      unlocked: progress.filter((p) => p.unlocked).length,
      total: progress.length,
      achievements: progress.map((p) => this.toDto(p.def, p.value, p.unlocked, done.get(p.def.slug) ?? null)),
    };
  }

  /**
   * Enregistre les succès nouvellement atteints et crédite leur récompense une seule fois :
   * la clé primaire (utilisateur, succès) bloque une double attribution, même en cas d'appels simultanés.
   */
  async check(userId: string): Promise<AchievementCheckDto> {
    const [stats, done] = await Promise.all([this.stats(userId), this.unlockedMap(userId)]);
    const candidates = newlyUnlocked(stats, done.keys());
    const granted: AchievementDef[] = [];
    for (const def of candidates) {
      try {
        await this.prisma.$transaction(async (tx) => {
          const row = await tx.achievement.upsert({ where: { slug: def.slug }, create: { slug: def.slug, title: def.title, description: def.description, rarity: def.rarity }, update: {} });
          await tx.userAchievement.create({ data: { userId, achievementId: row.id } });
          const r = achievementReward([def]);
          await tx.user.update({ where: { id: userId }, data: { coins: { increment: r.coins }, xp: { increment: r.xp } } });
          await tx.xpEvent.create({ data: { userId, amount: r.xp, reason: 'achievement', refId: def.slug } });
        });
        granted.push(def);
      } catch (e) {
        if (!(e instanceof Prisma.PrismaClientKnownRequestError && e.code === 'P2002')) throw e;
      }
    }
    const reward = achievementReward(granted);
    const at = this.clock.now();
    return { unlocked: granted.map((d) => this.toDto(d, d.target, true, at)), coinsGained: reward.coins, xpGained: reward.xp };
  }
}
