import { NextRequest, NextResponse } from 'next/server';
import staticVocabularies from '../../../../data/vocabularies.json';

export const dynamic = 'force-dynamic';

export interface SavedVocabularyItem {
  id: string;
  userEmail: string;
  word: string;
  meaning: string;
  ipa?: string;
  pos?: string;
  phraseType?: string;
  contextSentence: string;
  animeTitle: string;
  animeSlug: string;
  episodeNumber: number;
  createdAt: string;
}

// In-memory cache loaded from static bundle in all runtimes (Cloudflare Edge, Node.js)
let memoizedVocabularies: SavedVocabularyItem[] = (staticVocabularies || []) as SavedVocabularyItem[];

function isEdgeRuntime(): boolean {
  return Boolean(
    typeof (globalThis as any).WebSocketPair !== 'undefined' ||
    (typeof navigator !== 'undefined' && navigator.userAgent === 'Cloudflare-Workers') ||
    process.env.CF_PAGES ||
    process.env.CLOUDFLARE ||
    process.env.VERCEL
  );
}

function getVocabularies(): SavedVocabularyItem[] {
  if (memoizedVocabularies && Array.isArray(memoizedVocabularies)) {
    return memoizedVocabularies;
  }
  memoizedVocabularies = (staticVocabularies || []) as SavedVocabularyItem[];
  return memoizedVocabularies;
}

function saveVocabularies(items: SavedVocabularyItem[]) {
  memoizedVocabularies = items;

  // Never attempt filesystem write in edge/worker environments
  if (isEdgeRuntime()) return;

  try {
    if (typeof process !== 'undefined' && process.cwd) {
      const fs = require('fs');
      const path = require('path');
      const vocabFile = path.join(process.cwd(), 'data/vocabularies.json');
      fs.writeFileSync(vocabFile, JSON.stringify(items, null, 2), 'utf8');
    }
  } catch (e) {
    console.warn('Cannot write to vocabularies.json in this runtime:', e);
  }
}

// GET: Fetch saved words for a specific user email
export async function GET(request: NextRequest) {
  const { searchParams } = request.nextUrl;
  const email = (searchParams.get('email') || '').trim().toLowerCase();

  const allVocabs = getVocabularies();

  if (!email || email === 'all') {
    return NextResponse.json({
      vocabularies: allVocabs,
      total: allVocabs.length,
    });
  }

  const userVocabs = allVocabs
    .filter((v) => {
      const vEmail = (v.userEmail || '').toLowerCase();
      return vEmail === email || vEmail.includes(email) || email.includes(vEmail);
    })
    .sort((a, b) => new Date(b.createdAt).getTime() - new Date(a.createdAt).getTime());

  return NextResponse.json({
    vocabularies: userVocabs,
    total: userVocabs.length,
  });
}

// POST: Save a new word or batch sync words to notebook
export async function POST(request: NextRequest) {
  try {
    const body = await request.json();

    // Batch sync support from client localStorage
    if (body.sync && Array.isArray(body.items)) {
      const allVocabs = getVocabularies();
      const map = new Map<string, SavedVocabularyItem>();

      for (const v of allVocabs) {
        if (v?.word) {
          map.set(`${v.word.toLowerCase()}_${v.contextSentence || ''}`, v);
        }
      }

      for (const it of body.items) {
        if (it?.word) {
          const key = `${it.word.toLowerCase()}_${it.contextSentence || ''}`;
          if (!map.has(key)) {
            map.set(key, it);
          }
        }
      }

      const merged = Array.from(map.values()).sort(
        (a, b) => new Date(b.createdAt).getTime() - new Date(a.createdAt).getTime()
      );
      saveVocabularies(merged);

      return NextResponse.json({
        success: true,
        count: merged.length,
        message: 'Đã đồng bộ từ vựng thành công!',
      });
    }

    const email = (body.email || body.userEmail || '').trim().toLowerCase();
    const word = (body.word || '').trim();
    const meaning = (body.meaning || body.short_mean || '').trim();
    const ipa = body.ipa || '';
    const pos = body.pos || '';
    const phraseType = body.phraseType || body.phrase_type || 'single';
    const contextSentence = (body.contextSentence || body.sentence || '').trim();
    const animeTitle = (body.animeTitle || 'Anime Song Ngữ').trim();
    const animeSlug = (body.animeSlug || '').trim();
    const episodeNumber = Number(body.episodeNumber) || 1;

    if (!word) {
      return NextResponse.json(
        { error: 'Từ vựng không được để trống.' },
        { status: 400 }
      );
    }

    const allVocabs = getVocabularies();

    // Check if duplicate entry exists for this user (same word and same episode/sentence)
    const existingIndex = allVocabs.findIndex(
      (v) =>
        (v.userEmail || '').toLowerCase() === email &&
        v.word.toLowerCase() === word.toLowerCase() &&
        (v.contextSentence === contextSentence || v.episodeNumber === episodeNumber)
    );

    if (existingIndex !== -1) {
      // Update meaning if missing
      if (meaning && !allVocabs[existingIndex].meaning) {
        allVocabs[existingIndex].meaning = meaning;
        saveVocabularies(allVocabs);
      }
      return NextResponse.json({
        success: true,
        item: allVocabs[existingIndex],
        message: 'Từ vựng đã có trong sổ tay của bạn.',
      });
    }

    const newItem: SavedVocabularyItem = {
      id: `voc_${Date.now()}_${Math.random().toString(36).substring(2, 6)}`,
      userEmail: email || 'local_user@chrome',
      word,
      meaning: meaning || 'Đang cập nhật nghĩa...',
      ipa,
      pos,
      phraseType,
      contextSentence,
      animeTitle,
      animeSlug,
      episodeNumber,
      createdAt: new Date().toISOString(),
    };

    allVocabs.unshift(newItem);
    saveVocabularies(allVocabs);

    return NextResponse.json({
      success: true,
      item: newItem,
      message: 'Đã lưu từ vựng vào Sổ tay cá nhân thành công!',
    });
  } catch (error: any) {
    console.error('Save Vocabulary Error:', error);
    return NextResponse.json(
      { error: error.message || 'Lỗi lưu từ vựng' },
      { status: 500 }
    );
  }
}

// DELETE: Remove word from notebook by id or word
export async function DELETE(request: NextRequest) {
  try {
    const { searchParams } = request.nextUrl;
    const id = searchParams.get('id');
    const word = searchParams.get('word');
    const email = (searchParams.get('email') || '').trim().toLowerCase();

    if (!id && !word) {
      return NextResponse.json(
        { error: 'ID hoặc Từ vựng là bắt buộc để xóa.' },
        { status: 400 }
      );
    }

    let allVocabs = getVocabularies();
    allVocabs = allVocabs.filter((v) => {
      if (email && (v.userEmail || '').toLowerCase() !== email) return true;
      if (id && v.id === id) return false;
      if (word && v.word.toLowerCase() === word.toLowerCase().trim()) return false;
      return true;
    });

    saveVocabularies(allVocabs);
    return NextResponse.json({ success: true, message: 'Đã xoá từ vựng khỏi sổ tay.' });
  } catch (error: any) {
    console.error('Delete Vocabulary Error:', error);
    return NextResponse.json(
      { error: error.message || 'Lỗi xoá từ vựng' },
      { status: 500 }
    );
  }
}
