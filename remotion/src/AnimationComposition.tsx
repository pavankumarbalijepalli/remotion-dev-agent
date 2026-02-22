import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

export type AnimationCompositionProps = {
  prompt: string;
  animationType: string;
};

const colorForType = (animationType: string): string => {
  const mapping: Record<string, string> = {
    flow: '#22d3ee',
    morph: '#c084fc',
    split: '#f59e0b',
    zoom: '#34d399',
    graph: '#60a5fa',
    step: '#f472b6',
    metamorphosis: '#f97316',
  };

  return mapping[animationType] ?? '#a3a3a3';
};

export const AnimationComposition: React.FC<AnimationCompositionProps> = ({prompt, animationType}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const rise = spring({frame, fps, durationInFrames: 120});
  const glow = interpolate(frame, [0, 90, 180], [0.2, 1, 0.3]);
  const xShift = interpolate(frame, [0, 180], [120, 1160]);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: '#0b1020',
        color: 'white',
        fontFamily: 'Inter, Arial, sans-serif',
        justifyContent: 'center',
        alignItems: 'center',
      }}
    >
      <div
        style={{
          position: 'absolute',
          width: 300,
          height: 300,
          borderRadius: 999,
          backgroundColor: colorForType(animationType),
          opacity: glow,
          filter: 'blur(30px)',
          transform: `translateX(${xShift - 640}px) scale(${0.6 + rise * 0.6})`,
        }}
      />
      <div
        style={{
          width: 980,
          padding: 36,
          border: '1px solid rgba(255,255,255,0.22)',
          borderRadius: 24,
          background: 'rgba(10,16,30,0.72)',
          backdropFilter: 'blur(8px)',
          transform: `translateY(${(1 - rise) * 90}px)`,
        }}
      >
        <div style={{fontSize: 26, opacity: 0.9, marginBottom: 12}}>Animation Type: {animationType}</div>
        <div style={{fontSize: 34, lineHeight: 1.25}}>{prompt}</div>
      </div>
    </AbsoluteFill>
  );
};
