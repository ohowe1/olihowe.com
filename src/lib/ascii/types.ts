export interface AsciiAnimationDef {
	/** Accessible description of the animation for screen readers. */
	label: string;
	/** Playback speed in frames per second. Defaults to 8. */
	fps?: number;
	/** Ordered list of monospace text frames. Keep line lengths consistent. */
	frames: readonly string[];
}
