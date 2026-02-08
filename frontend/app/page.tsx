'use client';

import Link from 'next/link';

export default function Home() {
  // For now, show a simple page without authentication check
  // until Better Auth is properly configured
  
  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-center">Todo App</h1>
      <p className="text-center mt-4 text-gray-600">
        Login required to access your tasks
      </p>
      <div className="mt-8 text-center">
        <Link href="/login" className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded">
          Login
        </Link>
      </div>
    </div>
  );
}