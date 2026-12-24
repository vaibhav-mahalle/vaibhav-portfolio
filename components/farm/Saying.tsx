'use client';
import { useEffect, useState } from 'react';
import { sayingIndex, sayings } from '@/lib/sayings';

// The server gives the saying of its last build. The browser corrects it if the day changed.
export default function Saying({ first }: { first: number }) {
  const [i, setI] = useState(first);
  useEffect(() => setI(sayingIndex(Date.now())), []);
  return (
    <>
      <p className="say" lang="mr">{sayings[i].mr}</p>
      <p className="mean">{sayings[i].en}</p>
    </>
  );
}
