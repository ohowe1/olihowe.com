<script lang="ts">
	import favicon from '#lib/assets/favicon.svg';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<title>Oliver Howe</title>
</svelte:head>

{@render children()}

<style>
	:global(:root) {
		color-scheme: light dark;
		--bg: #fff;
		--fg: #111;
		--muted: #555;
		--tip-bg: #111;
		--tip-fg: #fff;
	}

	@media (prefers-color-scheme: dark) {
		:global(:root) {
			--bg: #1a1a1a;
			--fg: #eee;
			--muted: #aaa;
			--tip-bg: #eee;
			--tip-fg: #1a1a1a;
		}
	}

	:global(*, *::before, *::after) {
		box-sizing: border-box;
	}

	:global(body) {
		margin: 0;
		font-family:
			-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
		line-height: 1.5;
		color: var(--fg);
		background: var(--bg);
	}

	:global(a) {
		color: inherit;
		text-decoration: underline;
		text-underline-offset: 0.2em;
		text-decoration-color: currentColor;
		transition: text-decoration-color 0.2s ease;
	}

	:global(a:hover),
	:global(a:focus-visible) {
		text-decoration-color: transparent;
	}
</style>
