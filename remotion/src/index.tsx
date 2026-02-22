import {Composition} from 'remotion';
import {AnimationComposition, AnimationCompositionProps} from './AnimationComposition';

export const RemotionRoot = () => {
  return (
    <Composition<AnimationCompositionProps>
      id="Animation"
      component={AnimationComposition}
      width={1280}
      height={720}
      fps={30}
      durationInFrames={180}
      defaultProps={{
        prompt: 'Abstract cinematic animation',
        animationType: 'flow',
      }}
    />
  );
};
