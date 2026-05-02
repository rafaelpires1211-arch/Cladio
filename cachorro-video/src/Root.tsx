import React from 'react';
import { Composition } from 'remotion';
import CachorroCorrend from './CachorroCorrend';

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="CachorroCorrend"
      component={CachorroCorrend}
      durationInFrames={180}
      fps={30}
      width={1280}
      height={720}
    />
  );
};
