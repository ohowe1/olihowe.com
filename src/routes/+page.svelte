<script lang="ts">
	import { AsciiAnimation, fsaeCar, jplVenusSar, rdmaThunderbolt } from '#lib';
</script>

<main class="page">
	<header class="header">
		<h1>Oliver Howe</h1>
		<nav class="links" aria-label="Social links">
			<a href="https://www.linkedin.com/in/oliver-howe" target="_blank" rel="noreferrer">
				LinkedIn
			</a>
			<span aria-hidden="true">·</span>
			<a href="https://github.com/ohowe1" target="_blank" rel="noreferrer">GitHub</a>
			<span aria-hidden="true">·</span>
			<a href="https://oli.how/resume" target="_blank">Resume</a>
		</nav>
	</header>

	<article class="story">
		<p class="intro">
			I'm an engineer studying at <a href="https://www.hmc.edu/" target="_blank" rel="noreferrer">
				Harvey Mudd College
			</a>, expecting to graduate in 2028. I have a strong background in robotics, mechanical
			design, and computer engineering. I'm passionate about solving difficult interdisciplinary
			engineering problems and learning new things.
		</p>

		<div class="row">
			<div class="text">
				<p>
					This <span class="date-tip" data-tip="Summer 2026"> past summer </span>
					at <a href="https://www.apple.com/" target="_blank" rel="noreferrer"> Apple </a>, I
					interned on the Platform Architecture Systems team in Cupertino engineering
					high-performance computing technologies on Apple platforms. As a part of this, I optimized
					and improved the functionality of
					<a
						href="https://developer.apple.com/documentation/technotes/tn3205-low-latency-communication-with-rdma-over-thunderbolt"
						target="_blank"
						rel="noreferrer"
					>
						RDMA over Thunderbolt
					</a>, reducing the CPU overhead by over 5x.
				</p>
			</div>
			<div class="art">
				<AsciiAnimation animation={rdmaThunderbolt} />
			</div>
		</div>

		<div class="row reverse">
			<div class="text">
				<p>
					I spent the
					<span class="date-tip" data-tip="Summer 2025"> summer before that </span>
					at
					<a href="https://www.jpl.nasa.gov/" target="_blank" rel="noreferrer">
						NASA's Jet Propulsion Laboratory
					</a>
					on the radar electronics team working on
					<a
						href="https://www.jpl.nasa.gov/news/then-there-were-3-nasa-to-collaborate-on-esas-new-venus-mission/"
						target="_blank"
						rel="noreferrer"
					>
						VenSAR
					</a>. I developed test automation systems, drastically reducing the engineering time
					required to validate the radar electronics for the mission.
				</p>
				<p>
					I have also spent
					<span class="date-tip" data-tip="Summer 2024, Summer 2023"> time </span>
					at
					<a href="https://www.wideswathresearch.com/" target="_blank" rel="noreferrer">
						Wide Swath Research
					</a> architecting and implementing software for their radar products and client projects.
				</p>
			</div>
			<div class="art">
				<AsciiAnimation animation={jplVenusSar} />
			</div>
		</div>

		<div class="row">
			<div class="text">
				<p>
					At Mudd, I'm a part of the <a
						href="https://harveymuddracing.com/"
						target="_blank"
						rel="noreferrer"
					>
						Formula SAE Team
					</a>, where I design, analyze, and manufacture the car's braking system. I am also
					involved in the school's
					<a
						href="https://sites.google.com/g.hmc.edu/hmc-machine-shop/home"
						target="_blank"
						rel="noreferrer"
					>
						machine shop
					</a>, where I teach students how to use the shop safely and effectively. I am a tutor/TA
					in several engineering courses and a member of the Tau Beta Pi honor society.
				</p>
			</div>
			<div class="art">
				<AsciiAnimation animation={fsaeCar} />
			</div>
		</div>
	</article>

	<footer class="contact">
		<p>Contact: oliver at this domain</p>
	</footer>
</main>

<style>
	.page {
		max-width: 56rem;
		margin: 0 auto;
		padding: 4rem 1.5rem;
	}

	.header {
		text-align: center;
		margin-bottom: 3rem;
	}

	h1 {
		margin: 0 0 0.75rem;
		font-size: 2rem;
		font-weight: 700;
	}

	.links {
		display: flex;
		justify-content: center;
		gap: 0.75rem;
	}

	.contact {
		margin-top: 4rem;
		text-align: center;
		font-size: 0.875rem;
		color: var(--muted);
	}

	.contact p {
		margin: 0;
	}

	.story {
		display: flex;
		flex-direction: column;
		gap: 3.5rem;
	}

	.intro {
		margin: 0;
	}

	.row {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 2.5rem;
	}

	.row.reverse {
		flex-direction: row-reverse;
	}

	.text {
		flex: 1;
		min-width: 0;
	}

	.text p {
		margin: 0 0 0.75rem;
	}

	.text p:last-child {
		margin-bottom: 0;
	}

	.date-tip {
		position: relative;
		cursor: help;
		text-decoration: underline dotted;
		text-underline-offset: 0.2em;
		text-decoration-thickness: 1px;
	}

	.date-tip::after {
		content: attr(data-tip);
		position: absolute;
		left: 50%;
		bottom: calc(100% + 0.4rem);
		transform: translateX(-50%);
		padding: 0.25rem 0.5rem;
		font-size: 0.75rem;
		line-height: 1.25;
		white-space: nowrap;
		color: var(--tip-fg);
		background: var(--tip-bg);
		border-radius: 0.25rem;
		pointer-events: none;
		opacity: 0;
		transition: opacity 0.15s ease;
	}

	.date-tip:hover::after {
		opacity: 1;
	}

	.art {
		flex-shrink: 0;
	}

	@media (max-width: 680px) {
		.row,
		.row.reverse {
			flex-direction: column;
			align-items: flex-start;
			gap: 1.25rem;
		}

		.art {
			align-self: center;
			max-width: 100%;
		}

		.art :global(.ascii-animation) {
			font-size: clamp(0.625rem, 2.8vw, 0.875rem);
		}
	}
</style>
