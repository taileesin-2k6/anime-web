import { NextRequest, NextResponse } from 'next/server';
import staticUsers from '../../../../../data/users.json';

export const dynamic = 'force-dynamic';

let memoizedUsers: any[] = (staticUsers || []) as any[];

function isEdgeRuntime(): boolean {
  return Boolean(
    typeof (globalThis as any).WebSocketPair !== 'undefined' ||
    (typeof navigator !== 'undefined' && navigator.userAgent === 'Cloudflare-Workers') ||
    process.env.CF_PAGES ||
    process.env.CLOUDFLARE ||
    process.env.VERCEL
  );
}

function getUsers(): any[] {
  if (memoizedUsers && Array.isArray(memoizedUsers) && memoizedUsers.length > 0) {
    return memoizedUsers;
  }
  memoizedUsers = (staticUsers || []) as any[];
  return memoizedUsers;
}

function saveUsers(users: any[]) {
  memoizedUsers = users;
  if (isEdgeRuntime()) return;

  try {
    if (typeof process !== 'undefined' && process.cwd) {
      const fs = require('fs');
      const path = require('path');
      const usersFile = path.join(process.cwd(), 'data/users.json');
      fs.writeFileSync(usersFile, JSON.stringify(users, null, 2), 'utf8');
    }
  } catch (e) {
    console.warn('Cannot write to users.json in this runtime:', e);
  }
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const name = (body.name || '').trim();
    const email = (body.email || '').trim().toLowerCase();
    const password = (body.password || '').trim();

    if (!name || !email || !password) {
      return NextResponse.json(
        { error: 'Vui lòng điền đầy đủ tên, email và mật khẩu.' },
        { status: 400 }
      );
    }

    if (!email.includes('@') || !email.includes('.')) {
      return NextResponse.json(
        { error: 'Địa chỉ email không đúng định dạng.' },
        { status: 400 }
      );
    }

    if (password.length < 6) {
      return NextResponse.json(
        { error: 'Mật khẩu phải có tối thiểu 6 ký tự.' },
        { status: 400 }
      );
    }

    const users = getUsers();

    // Enforce 1 account per Gmail/email strictly
    const existingUser = users.find((u) => (u.email || '').toLowerCase() === email);
    if (existingUser) {
      return NextResponse.json(
        {
          error:
            'Email này đã được đăng ký tài khoản! Mỗi địa chỉ Gmail chỉ có thể tạo 1 tài khoản trên AniStore. Vui lòng chuyển sang Đăng Nhập.',
        },
        { status: 400 }
      );
    }

    const newUser = {
      id: `usr_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`,
      name,
      email,
      password,
      createdAt: new Date().toISOString(),
    };

    users.push(newUser);
    saveUsers(users);

    return NextResponse.json({
      success: true,
      user: {
        id: newUser.id,
        name: newUser.name,
        email: newUser.email,
      },
    });
  } catch (error: any) {
    console.error('Register API Error:', error);
    return NextResponse.json(
      { error: error.message || 'Lỗi xử lý đăng ký' },
      { status: 500 }
    );
  }
}
