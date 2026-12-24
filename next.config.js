/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // The folder name changes when a farm file changes (scripts/gen-farm.mjs), so a browser can keep these files.
  headers: async () => [{ source: '/farm/:path*', headers: [{ key: 'Cache-Control', value: 'public, max-age=31536000, immutable' }] }],
};

module.exports = nextConfig;
