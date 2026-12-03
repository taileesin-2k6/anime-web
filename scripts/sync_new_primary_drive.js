const fs = require('fs');
const path = require('path');
const { getAccessToken, findFileByName, createShortcut, PRIMARY_FOLDER_ID, BACKUP_FOLDER_ID } = require('./dual_drive_sync.js');

const WORKSPACE = path.join(__dirname, '..');
const DATA_JSON = path.join(WORKSPACE, 'data', 'anime.json');
const PUBLIC_JSON = path.join(WORKSPACE, 'public', 'anime.json');

async function getUserOAuthToken() {
  try {
    const rcloneConf = fs.readFileSync(path.join(process.env.HOME || '', '.config', 'rclone', 'rclone.conf'), 'utf-8');
    const tokenMatch = rcloneConf.match(/token\s*=\s*(\{.*?\})/);
    const cidMatch = rcloneConf.match(/client_id\s*=\s*(\S+)/);
    const csMatch = rcloneConf.match(/client_secret\s*=\s*(\S+)/);
    if (tokenMatch && cidMatch && csMatch) {
      const parsed = JSON.parse(tokenMatch[1]);
      if (parsed.refresh_token) {
        const res = await fetch('https://oauth2.googleapis.com/token', {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: new URLSearchParams({
            client_id: cidMatch[1],
            client_secret: csMatch[1],
            refresh_token: parsed.refresh_token,
            grant_type: 'refresh_token',
          }).toString(),
        });
        if (res.ok) {
          const refreshed = await res.json();
          if (refreshed.access_token) return refreshed.access_token;
        }
      }
      return parsed.access_token;
    }
  } catch (e) {}
  return null;
}

async function listAllInFolder(token, folderId) {
  const map = new Map();
  let pageToken = '';
  do {
    const url = `https://www.googleapis.com/drive/v3/files?q='${folderId}'+in+parents+and+trashed=false&fields=nextPageToken,files(id,name,size,mimeType,shortcutDetails)&pageSize=200&supportsAllDrives=true` + (pageToken ? `&pageToken=${pageToken}` : '');
    const res = await fetch(url, { headers: { Authorization: `Bearer ${token}` } });
    const data = await res.json();
    for (const f of data.files || []) {
      map.set(f.name, f);
    }
    pageToken = data.nextPageToken || '';
  } while (pageToken);
  return map;
}

async function makePublic(userToken, saToken, fileId) {
  for (const t of [userToken, saToken].filter(Boolean)) {
    try {
      const res = await fetch(`https://www.googleapis.com/drive/v3/files/${fileId}/permissions?supportsAllDrives=true`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${t}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ role: 'reader', type: 'anyone' }),
      });
      if (res.ok) return true;
    } catch {}
  }
  return false;
}

async function main() {
  const saToken = await getAccessToken();
  const userToken = await getUserOAuthToken();

  const primaryFiles = await listAllInFolder(saToken, PRIMARY_FOLDER_ID);
  const backupFiles = await listAllInFolder(saToken, BACKUP_FOLDER_ID);

  console.log(`Found ${primaryFiles.size} files in new primary folder (${PRIMARY_FOLDER_ID})`);
  console.log(`Found ${backupFiles.size} items in backup folder (${BACKUP_FOLDER_ID})`);

  const animeList = JSON.parse(fs.readFileSync(DATA_JSON, 'utf-8'));

  // Ensure Chitose Ep 21 entry exists
  const chitose = animeList.find((a) => a.slug === 'chitose-kun-wa-ramune-bin-no-naka');
  if (chitose && !chitose.episodes.some((e) => e.episodeNumber === 21)) {
    chitose.episodes.push({
      id: 'ep-21-bilingual',
      episodeNumber: 21,
      title: 'Tập 21 : Lighting a Fire in Your Heart',
      videoUrl: '/videos/chitose_ep21_bilingual.mp4',
      duration: '37:15',
      createdAt: new Date().toISOString(),
      filename: 'chitose_ep21_bilingual.mp4',
    });
    chitose.episodes.sort((a, b) => a.episodeNumber - b.episodeNumber);
    chitose.updatedAt = new Date().toISOString();
  }

  let migratedCount = 0;
  let pendingCount = 0;

  for (const anime of animeList) {
    for (const ep of anime.episodes || []) {
      const fn = ep.filename;
      if (!fn) continue;
      const pFile = primaryFiles.get(fn);
      if (!pFile || Number(pFile.size || 0) < 50 * 1024 * 1024) {
        pendingCount++;
        console.log(`[PENDING] ${fn} not yet complete in new Drive`);
        continue;
      }

      const newPrimaryId = pFile.id;
      const changedPrimary = ep.gdriveId !== newPrimaryId;

      if (changedPrimary) {
        await makePublic(userToken, saToken, newPrimaryId);
      }

      // Sync backup shortcut in 2006
      const bFile = backupFiles.get(fn);
      let backupId = ep.backupId;
      if (bFile && bFile.shortcutDetails && bFile.shortcutDetails.targetId === newPrimaryId) {
        backupId = bFile.id;
      } else {
        if (bFile) {
          await fetch(`https://www.googleapis.com/drive/v3/files/${bFile.id}?supportsAllDrives=true`, {
            method: 'DELETE',
            headers: { Authorization: `Bearer ${saToken}` },
          }).catch(() => {});
        }
        backupId = await createShortcut(saToken, newPrimaryId, fn, BACKUP_FOLDER_ID);
      }

      ep.gdriveId = newPrimaryId;
      ep.backupId = backupId;
      ep.videoUrl = `https://drive.google.com/open?id=${newPrimaryId}`;
      migratedCount++;
    }
  }

  for (const outPath of [DATA_JSON, PUBLIC_JSON]) {
    fs.writeFileSync(outPath, JSON.stringify(animeList, null, 2), 'utf-8');
  }

  console.log(`DONE! Synced to new primary Drive: ${migratedCount} episodes. Pending transfer: ${pendingCount} episodes.`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
