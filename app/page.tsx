import FarmHome from '@/components/farm/FarmHome';

// The newest essay and the saying of the day come from the server.
export const revalidate = 3600;

export default function Home() {
  return <FarmHome />;
}
