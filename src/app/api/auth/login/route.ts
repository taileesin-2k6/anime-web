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

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const loginInput = (body.email || body.username || '').trim().toLowerCase();
    const password = (body.password || '').trim();

    if (!loginInput || !password) {
      return NextResponse.json(
        { error: 'Vui lòng nhập đầy đủ Email/Tên tài khoản và Mật khẩu.' },
        { status: 400 }
      );
    }

    const users = getUsers();
    const user = users.find(
      (u) =>
        (u.email || '').toLowerCase() === loginInput ||
        (u.name || '').toLowerCase() === loginInput
    );

    if (!user) {
      return NextResponse.json(
        { error: 'Tài khoản hoặc email không tồn tại trong hệ thống.' },
        { status: 404 }
      );
    }

    if (user.password !== password) {
      return NextResponse.json(
        { error: 'Mật khẩu không chính xác. Vui lòng thử lại.' },
        { status: 400 }
      );
    }

    return NextResponse.json({
      success: true,
      user: {
        id: user.id,
        name: user.name,
        email: user.email,
      },
    });
  } catch (error: any) {
    console.error('Login API Error:', error);
    return NextResponse.json(
      { error: error.message || 'Lỗi xử lý đăng nhập' },
      { status: 500 }
    );
  }
}
