import { NextRequest, NextResponse } from 'next/server';

export function proxy(request: NextRequest) {
    const { pathname } = request.nextUrl;

    const accessToken = request.cookies.get('access_token')?.value;
    const adminToken = request.cookies.get('admin_access_token')?.value;

    // Auth-only pages: redirect authenticated users AWAY from these (they're already logged in)
    const authPages = ['/login', '/sign-up', '/verify', '/forgot-password', '/reset-password'];
    const isAuthPage = authPages.some(page => pathname.startsWith(page));

    // Define public paths (API routes, static assets, etc.)
    const isPublicPath =
        pathname.startsWith('/api/') ||
        pathname.startsWith('/_next/') ||
        pathname.startsWith('/favicon') ||
        pathname === '/favicon.ico';

    // Allow public paths to pass through
    if (isPublicPath || pathname === '/') {
        return NextResponse.next();
    }

    // Allow authenticated users to visit auth pages freely (they'll see their profile header)
    // No redirect needed — the GlobalHeader handles showing the correct UI

    // Handle Admin Routes separately
    if (pathname.startsWith('/admin')) {
        // Allow access to admin login page
        if (pathname === '/admin/login') {
            // If already logged in as admin, redirect to dashboard
            if (adminToken) {
                return NextResponse.redirect(new URL('/admin/dashboard', request.url));
            }
            return NextResponse.next();
        }

        // Protect other admin routes
        if (!adminToken) {
            return NextResponse.redirect(new URL('/admin/login', request.url));
        }

        return NextResponse.next();
    }

    // If user does NOT have token and tries to access protected pages (non-admin)
    // Also check for refresh_token — if present, the client-side auth layer
    // will handle token refresh seamlessly. Blocking here would cause Next.js
    // to cache a 307 redirect, breaking subsequent client-side navigations.
    const refreshToken = request.cookies.get('refresh_token')?.value;
    if (!accessToken && !refreshToken && !isAuthPage) {
        return NextResponse.redirect(new URL('/login', request.url));
    }

    return NextResponse.next();
}

export const config = {
    matcher: [
        /*
         * Match all request paths except:
         * - _next/static (static files)
         * - _next/image (image optimization files)
         * - favicon.ico (favicon file)
         * - public files
         */
        '/((?!_next/static|_next/image|favicon.ico|.*\\.(?:svg|png|jpg|jpeg|gif|webp)$).*)',
    ],
};

export { proxy as middleware };
