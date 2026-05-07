import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  serverExternalPackages: ['mongodb', 'bcryptjs', 'jsonwebtoken'],
  // Removed turbo configuration to fix type error
};

export default nextConfig;
