/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  // Static export for GitHub Pages (or other static hosts) in production builds.
  // basePath must match the GitHub Pages project path (repo name).
  ...(process.env.NODE_ENV === 'production' && {
    output: 'export',
    images: {
      unoptimized: true,
    },
    basePath: '/MLOps_Dashboard',
    assetPrefix: '/MLOps_Dashboard',
  }),
}

module.exports = nextConfig
