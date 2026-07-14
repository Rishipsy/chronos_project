import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';
import Link from 'next/link';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'Chronos',
  description: 'Chronos Platform',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={`${inter.className} flex h-screen bg-gray-50 text-gray-900`}>
        <aside className="w-64 bg-white shadow-md flex-shrink-0">
          <div className="p-6">
            <h1 className="text-2xl font-bold text-indigo-600">Chronos</h1>
          </div>
          <nav className="mt-6 flex flex-col gap-2 px-4">
            <Link href="/dashboard" className="p-2 hover:bg-gray-100 rounded transition-colors">Dashboard</Link>
            <Link href="/upload" className="p-2 hover:bg-gray-100 rounded transition-colors">Upload Data</Link>
            <Link href="/scenarios" className="p-2 hover:bg-gray-100 rounded transition-colors">Run Scenario</Link>
          </nav>
        </aside>
        <main className="flex-1 overflow-y-auto p-8">
          {children}
        </main>
      </body>
    </html>
  );
}
