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

const LOCAL_STORAGE_KEY = 'ani_vocabularies';

function getStorageKey(userEmail?: string): string {
  const cleanEmail = (userEmail || '').trim().toLowerCase();
  return cleanEmail ? `${LOCAL_STORAGE_KEY}_${cleanEmail}` : LOCAL_STORAGE_KEY;
}

/**
 * Lấy danh sách từ vựng từ localStorage của trình duyệt.
 * Kết hợp cả kho từ chung (khi chưa đăng nhập) và kho từ của tài khoản hiện tại.
 */
export function getLocalVocabularies(userEmail?: string): SavedVocabularyItem[] {
  if (typeof window === 'undefined') return [];

  try {
    const listMap = new Map<string, SavedVocabularyItem>();

    // 1. Lấy từ kho chung (guest / local)
    const rawGlobal = localStorage.getItem(LOCAL_STORAGE_KEY);
    if (rawGlobal) {
      const items: SavedVocabularyItem[] = JSON.parse(rawGlobal);
      if (Array.isArray(items)) {
        for (const item of items) {
          if (item?.word) {
            const key = `${(item.word || '').toLowerCase()}_${(item.contextSentence || '').trim()}`;
            listMap.set(key, item);
          }
        }
      }
    }

    // 2. Nếu có email, lấy thêm từ kho riêng của tài khoản
    const cleanEmail = (userEmail || '').trim().toLowerCase();
    if (cleanEmail) {
      const rawUser = localStorage.getItem(`${LOCAL_STORAGE_KEY}_${cleanEmail}`);
      if (rawUser) {
        const items: SavedVocabularyItem[] = JSON.parse(rawUser);
        if (Array.isArray(items)) {
          for (const item of items) {
            if (item?.word) {
              const key = `${(item.word || '').toLowerCase()}_${(item.contextSentence || '').trim()}`;
              listMap.set(key, item);
            }
          }
        }
      }
    }

    const merged = Array.from(listMap.values());
    merged.sort((a, b) => new Date(b.createdAt || 0).getTime() - new Date(a.createdAt || 0).getTime());
    return merged;
  } catch (e) {
    console.error('Error reading localStorage vocabularies:', e);
    return [];
  }
}

/**
 * Lưu một từ vựng mới vào localStorage.
 */
export function saveLocalVocabulary(item: SavedVocabularyItem, userEmail?: string): SavedVocabularyItem[] {
  if (typeof window === 'undefined') return [];

  try {
    const email = (userEmail || item.userEmail || '').trim().toLowerCase();
    const currentList = getLocalVocabularies(email);

    // Kiểm tra trùng lặp (trùng word và contextSentence)
    const existingIndex = currentList.findIndex(
      (v) =>
        (v.word || '').toLowerCase().trim() === (item.word || '').toLowerCase().trim() &&
        (v.contextSentence || '').trim() === (item.contextSentence || '').trim()
    );

    let updatedList: SavedVocabularyItem[];
    if (existingIndex !== -1) {
      // Cập nhật nghĩa nếu bản ghi cũ thiếu
      updatedList = [...currentList];
      updatedList[existingIndex] = {
        ...updatedList[existingIndex],
        ...item,
        meaning: item.meaning || updatedList[existingIndex].meaning,
      };
    } else {
      updatedList = [item, ...currentList];
    }

    // Lưu vào kho chung
    localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(updatedList));

    // Nếu có email, lưu cả vào kho riêng của email
    if (email) {
      localStorage.setItem(`${LOCAL_STORAGE_KEY}_${email}`, JSON.stringify(updatedList));
    }

    // Phát sự kiện toàn window để các tab/component tự động cập nhật
    window.dispatchEvent(new CustomEvent('vocabulary-changed', { detail: { action: 'save', item } }));
    return updatedList;
  } catch (e) {
    console.error('Error saving to localStorage:', e);
    return [];
  }
}

/**
 * Xóa một từ vựng khỏi localStorage.
 */
export function removeLocalVocabulary(idOrWord: string, userEmail?: string): SavedVocabularyItem[] {
  if (typeof window === 'undefined') return [];

  try {
    const email = (userEmail || '').trim().toLowerCase();
    const currentList = getLocalVocabularies(email);
    const target = idOrWord.trim().toLowerCase();

    const updatedList = currentList.filter(
      (v) => v.id !== idOrWord && (v.word || '').toLowerCase().trim() !== target
    );

    localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(updatedList));
    if (email) {
      localStorage.setItem(`${LOCAL_STORAGE_KEY}_${email}`, JSON.stringify(updatedList));
    }

    window.dispatchEvent(new CustomEvent('vocabulary-changed', { detail: { action: 'delete', idOrWord } }));
    return updatedList;
  } catch (e) {
    console.error('Error removing from localStorage:', e);
    return [];
  }
}

/**
 * Đồng bộ hai chiều giữa localStorage và danh sách từ server trả về.
 */
export function syncLocalWithRemote(serverItems: SavedVocabularyItem[], userEmail?: string): SavedVocabularyItem[] {
  if (typeof window === 'undefined') return serverItems || [];

  try {
    const email = (userEmail || '').trim().toLowerCase();
    const localItems = getLocalVocabularies(email);

    const map = new Map<string, SavedVocabularyItem>();

    // 1. Nạp từ local trước
    for (const item of localItems) {
      if (item?.word) {
        const key = `${(item.word || '').toLowerCase()}_${(item.contextSentence || '').trim()}`;
        map.set(key, item);
      }
    }

    // 2. Nạp từ server (ghi đè hoặc bổ sung)
    for (const item of serverItems || []) {
      if (item?.word) {
        const key = `${(item.word || '').toLowerCase()}_${(item.contextSentence || '').trim()}`;
        const existing = map.get(key);
        if (existing) {
          map.set(key, {
            ...existing,
            ...item,
            meaning: item.meaning || existing.meaning,
          });
        } else {
          map.set(key, item);
        }
      }
    }

    const merged = Array.from(map.values());
    merged.sort((a, b) => new Date(b.createdAt || 0).getTime() - new Date(a.createdAt || 0).getTime());

    localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(merged));
    if (email) {
      localStorage.setItem(`${LOCAL_STORAGE_KEY}_${email}`, JSON.stringify(merged));
    }

    return merged;
  } catch (e) {
    console.error('Error syncing local and remote vocabularies:', e);
    return serverItems || [];
  }
}
