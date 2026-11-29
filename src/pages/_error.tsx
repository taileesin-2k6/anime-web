import React, { useEffect } from 'react';
import { NextPageContext } from 'next';

interface ErrorProps {
  statusCode?: number;
}

export default function ErrorPage({ statusCode }: ErrorProps) {
  useEffect(() => {
    // Auto-reload after 1.5s to seamlessly recover from transient cold-start or edge stall
    const timer = setTimeout(() => {
      if (typeof window !== 'undefined') {
        window.location.reload();
      }
    }, 1500);
    return () => clearTimeout(timer);
  }, []);

  return (
    <div style={{
      minHeight: '100vh',
      backgroundColor: '#0b0d13',
      color: '#f3f4f6',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      fontFamily: 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
      padding: '16px'
    }}>
      <div style={{
        maxWidth: '440px',
        width: '100%',
        backgroundColor: '#131620',
        border: '1px solid #1f2937',
        borderRadius: '16px',
        padding: '32px 24px',
        textAlign: 'center',
        boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.5)'
      }}>
        <div style={{
          width: '56px',
          height: '56px',
          borderRadius: '16px',
          backgroundColor: 'rgba(244, 63, 94, 0.1)',
          border: '1px solid rgba(244, 63, 94, 0.2)',
          color: '#f43f5e',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          margin: '0 auto 20px auto',
          fontSize: '24px',
          fontWeight: 'bold'
        }}>
          !
        </div>
        <h2 style={{ fontSize: '18px', fontWeight: 'bold', margin: '0 0 8px 0', color: '#ffffff' }}>
          Đang kết nối lại Cloudflare Edge...
        </h2>
        <p style={{ fontSize: '13px', color: '#9ca3af', lineHeight: '1.6', margin: '0 0 24px 0' }}>
          {statusCode
            ? `Máy chủ phản hồi mã ${statusCode}. Hệ thống đang tự động tải lại...`
            : 'Đang tự động nạp lại trang để duy trì phiên xem phim...'}
        </p>
        <div style={{ display: 'flex', gap: '10px', justifyContent: 'center' }}>
          <button
            type="button"
            onClick={() => {
              if (typeof window !== 'undefined') window.location.reload();
            }}
            style={{
              padding: '10px 20px',
              borderRadius: '10px',
              backgroundColor: '#e11d48',
              color: '#ffffff',
              fontSize: '13px',
              fontWeight: '600',
              border: 'none',
              cursor: 'pointer'
            }}
          >
            Tải lại ngay
          </button>
          <a
            href="/"
            style={{
              padding: '10px 20px',
              borderRadius: '10px',
              backgroundColor: '#1f2937',
              color: '#e5e7eb',
              fontSize: '13px',
              fontWeight: '600',
              textDecoration: 'none',
              display: 'inline-block'
            }}
          >
            Về Trang Chủ
          </a>
        </div>
      </div>
    </div>
  );
}

ErrorPage.getInitialProps = ({ res, err }: NextPageContext) => {
  const statusCode = res ? res.statusCode : err ? err.statusCode : 404;
  return { statusCode };
};
