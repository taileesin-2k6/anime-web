import { Anime } from './types';
import staticAnimeList from '../../data/anime.json';

// In all runtimes (Cloudflare Workers, Edge, Serverless, Node.js),
// statically bundle the complete anime dataset directly into memory.
let memoizedAnimeList: Anime[] = (staticAnimeList || []) as unknown as Anime[];

function isEdgeRuntime(): boolean {
  return Boolean(
    typeof (globalThis as any).WebSocketPair !== 'undefined' ||
    (typeof navigator !== 'undefined' && navigator.userAgent === 'Cloudflare-Workers') ||
    process.env.CF_PAGES ||
    process.env.CLOUDFLARE ||
    process.env.VERCEL ||
    process.env.NODE_ENV === 'production'
  );
}

export function getAllAnime(): Anime[] {
  if (memoizedAnimeList && Array.isArray(memoizedAnimeList) && memoizedAnimeList.length > 0) {
    return memoizedAnimeList;
  }

  // Fallback to static bundle if somehow memoized is empty
  memoizedAnimeList = (staticAnimeList || []) as unknown as Anime[];
  return memoizedAnimeList;
}

export function saveAllAnime(animes: Anime[]): void {
  memoizedAnimeList = animes;

  // Never attempt filesystem write in edge/worker production environments
  if (isEdgeRuntime()) return;

  try {
    if (typeof process !== 'undefined' && process.cwd) {
      const fs = require('fs');
      const path = require('path');
      const dataDir = path.join(process.cwd(), 'data');
      const dbFilePath = path.join(dataDir, 'anime.json');

      if (!fs.existsSync(dataDir)) {
        fs.mkdirSync(dataDir, { recursive: true });
      }
      fs.writeFileSync(dbFilePath, JSON.stringify(animes, null, 2), 'utf-8');
    }
  } catch (e) {
    console.warn('Cannot write to filesystem in this runtime:', e);
  }
}

export function getAnimeByIdOrSlug(idOrSlug?: string): Anime | null {
  if (!idOrSlug) return null;
  const animes = getAllAnime();
  const lower = idOrSlug.trim().toLowerCase();
  return animes.find(a => (a.id && a.id.toLowerCase() === lower) || (a.slug && a.slug.toLowerCase() === lower)) || null;
}

export function createAnime(data: Omit<Anime, 'id' | 'createdAt' | 'updatedAt' | 'episodes'> & { episodes?: Anime['episodes'] }): Anime {
  const animes = getAllAnime();
  const id = Date.now().toString(36) + Math.random().toString(36).substring(2, 6);
  const now = new Date().toISOString();

  const newAnime: Anime = {
    ...data,
    id,
    episodes: data.episodes || [],
    createdAt: now,
    updatedAt: now,
  };

  animes.unshift(newAnime);
  saveAllAnime(animes);
  return newAnime;
}

export function updateAnime(id: string, updates: Partial<Anime>): Anime | null {
  const animes = getAllAnime();
  const index = animes.findIndex(a => a.id === id);
  if (index === -1) return null;

  animes[index] = {
    ...animes[index],
    ...updates,
    updatedAt: new Date().toISOString(),
  };

  saveAllAnime(animes);
  return animes[index];
}

export function deleteAnime(id: string): boolean {
  const animes = getAllAnime();
  const filtered = animes.filter(a => a.id !== id);
  if (filtered.length === animes.length) return false;

  saveAllAnime(filtered);
  return true;
}

