<script lang="ts">
	import type { AsciiAnimationDef } from '../ascii/types';

	interface Props {
		animation: AsciiAnimationDef;
		fps?: number;
		playing?: boolean;
		loop?: boolean;
		class?: string;
	}

	let {
		animation,
		fps = animation.fps ?? 8,
		playing = true,
		loop = true,
		class: className = ''
	}: Props = $props();

	let frameIndex = $state(0);
	let preEl: HTMLPreElement | undefined = $state();
	let isVisible = $state(true);
	let isPageVisible = $state(true);
	let prefersReducedMotion = $state(false);

	const totalFrames = $derived(animation.frames.length);

	$effect(() => {
		void animation;
		frameIndex = 0;
	});

	const dimensions = $derived.by(() => {
		let maxCols = 0;
		let maxRows = 0;
		for (const frame of animation.frames) {
			let rows = 1;
			let lineStart = 0;
			for (let i = 0; i <= frame.length; i++) {
				if (i === frame.length || frame.charCodeAt(i) === 10) {
					const len = i - lineStart;
					if (len > maxCols) maxCols = len;
					if (i < frame.length) rows++;
					lineStart = i + 1;
				}
			}
			if (rows > maxRows) maxRows = rows;
		}
		return { cols: maxCols, rows: maxRows };
	});

	// Pause when scrolled offscreen, tab is hidden, or reduced motion is preferred
	$effect(() => {
		const media = window.matchMedia('(prefers-reduced-motion: reduce)');
		prefersReducedMotion = media.matches;
		const onMediaChange = (e: MediaQueryListEvent) => (prefersReducedMotion = e.matches);
		media.addEventListener('change', onMediaChange);

		isPageVisible = !document.hidden;
		const onVisibilityChange = () => (isPageVisible = !document.hidden);
		document.addEventListener('visibilitychange', onVisibilityChange);

		let observer: IntersectionObserver | undefined;
		if (preEl && 'IntersectionObserver' in window) {
			observer = new IntersectionObserver(
				(entries) => (isVisible = entries.some((entry) => entry.isIntersecting)),
				{ threshold: 0 }
			);
			observer.observe(preEl);
		}

		return () => {
			media.removeEventListener('change', onMediaChange);
			document.removeEventListener('visibilitychange', onVisibilityChange);
			observer?.disconnect();
		};
	});

	$effect(() => {
		const shouldRun =
			playing && isVisible && isPageVisible && !prefersReducedMotion && totalFrames > 1 && fps > 0;
		if (!shouldRun) return;

		const id = setInterval(() => {
			if (loop) {
				frameIndex = (frameIndex + 1) % totalFrames;
			} else if (frameIndex < totalFrames - 1) {
				frameIndex++;
			} else {
				clearInterval(id);
			}
		}, 1000 / fps);

		return () => clearInterval(id);
	});
</script>

<pre
	bind:this={preEl}
	class="ascii-animation {className}"
	role="img"
	aria-label={animation.label}
	style:min-width="{dimensions.cols}ch"
	style:min-height="{dimensions.rows * 1.25}em">{animation.frames[frameIndex] ?? ''}</pre>

<style>
	.ascii-animation {
		margin: 0;
		font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
		font-size: 0.875rem;
		line-height: 1.25;
		white-space: pre;
		user-select: none;
		overflow-x: auto;
	}
</style>
