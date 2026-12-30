<script lang="ts">
	import { resolve } from '$app/paths';
	import { AsciiAnimation, notFound } from '#lib';
</script>

<main class="page">
	<AsciiAnimation animation={notFound} />
	<a href={resolve('/')}>Go back home</a>
</main>

<style>
	.page {
		min-height: 100svh;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		gap: 2rem;
		padding: 2rem 1.5rem;
	}

	@media (max-width: 680px) {
		.page :global(.ascii-animation) {
			font-size: clamp(0.625rem, 2.8vw, 0.875rem);
		}
	}
</style>
