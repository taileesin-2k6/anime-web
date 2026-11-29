import React, { Suspense } from 'react';
import { notFound } from 'next/navigation';
import { getAnimeByIdOrSlug, getAllAnime } from '@/lib/db';
import WatchClient from './WatchClient';

export const dynamic = 'force-static';
export const dynamicParams = true;
export const revalidate = false;

export function generateStaticParams() {
  const animes = getAllAnime();
  const paths: { id: string }[] = [];
  for (const a of animes) {
    if (a.slug) paths.push({ id: a.slug });
    if (a.id && a.id !== a.slug) paths.push({ id: a.id });
  }
  return paths;
}

interface WatchPageProps {
  params: Promise<{ id: string }>;
  searchParams?: Promise<{ [key: string]: string | string[] | undefined }>;
}

export async function generateMetadata({ params }: WatchPageProps) {
  try {
    const { id } = await params;
    const anime = getAnimeByIdOrSlug((id || '').trim());
    if (!anime) return { title: 'Không tìm thấy Anime - AniStore' };

    return {
      title: `Xem Phim ${anime.title} - AniStore`,
      description: anime.description || `Xem anime ${anime.title} full HD vietsub online`,
    };
  } catch {
    return { title: 'Xem Phim Anime Song Ngữ - AniStore' };
  }
}

export default async function WatchPage({ params }: WatchPageProps) {
  try {
    const resolvedParams = await params;
    const rawId = (resolvedParams?.id || '').trim();
    const anime = getAnimeByIdOrSlug(rawId);

    if (!anime) {
      notFound();
    }

    const initialEpNumber = anime.episodes?.[0]?.episodeNumber || 1;
    return (
      <Suspense fallback={<div className="min-h-screen bg-[#0b0d13]" />}>
        <WatchClient anime={anime} initialEpNumber={initialEpNumber} />
      </Suspense>
    );
  } catch (err: any) {
    if (err?.digest?.startsWith('NEXT_NOT_FOUND')) {
      throw err;
    }
    console.error('[WatchPage Server Error]', err);
    // Graceful fallback to avoid raw 500 error page
    const all = getAllAnime();
    if (all.length > 0) {
      return (
        <Suspense fallback={<div className="min-h-screen bg-[#0b0d13]" />}>
          <WatchClient anime={all[0]} initialEpNumber={1} />
        </Suspense>
      );
    }
    notFound();
  }
}

