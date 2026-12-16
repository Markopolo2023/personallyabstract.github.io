---
title: "A Gliding Arc Ozone Generator"
subtitle: "A fluorescent ballast, a TV flyback and two diverging electrodes: a dancing arc that smells like a thunderstorm, and the chemistry behind it."
description: "How I built a gliding arc discharge (GAD) ozone generator powered by a flyback transformer driven from a fluorescent tube ballast, with the physics of the power chain, the arc, and the chemistry of turning O2 into O3."
date: 2026-12-15
category: Plasma Build
tags: [plasma, ozone, high-voltage, diy, chemistry]
image: /assets/img/projects/gliding-arc-ozone-generator/cover.jpg
thumb_text: "O₃"
redirect_from: []
order: 4
---

> **Warning:** This project involves lethal mains voltage, tens of kilovolts at the output, and a toxic gas. It is a write-up of what I built and why it works, not a set of instructions. Don't attempt anything like it without real high-voltage experience, and never run an ozone generator in an occupied space.

The smell after a lightning storm is ozone, O₃, made when electrical discharges split oxygen molecules in the air. I wanted to make that chemistry happen on my bench, and I wanted to do it with a gliding arc: a discharge that climbs up between two curved electrodes, stretches, snaps and starts over many times a second.

The power comes from parts most people throw away. An electronic ballast from a fluorescent shop light drives the primary of a flyback transformer salvaged from an old CRT television, and the flyback's output feeds the electrodes. This page explains how each piece works, what the arc is doing physically, and how oxygen becomes ozone (and, in air, why it sometimes doesn't).

<figure>
  <img src="/assets/img/projects/gliding-arc-ozone-generator/01.jpg" alt="A glass mason jar sealed with a white lid and red sealant, clamped to a ring stand in front of a brick wall. A violet arc glows inside the jar. Tubing, a valve, an alligator clip lead and a needle pass through the lid, a small amount of liquid sits at the bottom, and a cluster of plastic stopcock fittings is attached near the base." loading="lazy" width="1200" height="1600">
  <figcaption>The reactor running: the violet arc inside a sealed jar, with the gas lines and the high-voltage lead coming through the lid. The bit of liquid at the bottom was there to capture ozone for a dissolved-oxygen analysis I never got around to running.</figcaption>
</figure>

## At a glance

- **Discharge:** gliding arc between two diverging electrodes, with gas blown in at the narrowest gap
- **Driver:** electronic ballast from a fluorescent tube fixture, running at tens of kilohertz
- **High voltage:** CRT television flyback transformer, primary driven by the ballast in place of the tube
- **Product:** ozone, plus nitrogen oxides when running on air
- **Feed gas:** room air, or bottled oxygen for higher ozone yield
<!-- MARK: add your specifics here: ballast model and wattage, flyback part or source, electrode material and shape, gap at the narrowest point, airflow, and what it cost. -->

## Why a gliding arc

I've spent a lot of time with plasmas: gliding arc reactors for nitrogen fixation and plasma chemistry, and lab work on what discharges do at gas and liquid interfaces. The gliding arc is one of my favorite discharges because it sits on the boundary between two worlds.

A welding arc is a **thermal plasma**: electrons, ions and neutral gas are all at roughly the same, extremely high temperature. A neon sign or a dielectric barrier discharge is a **non-thermal plasma**: the electrons are energetic, but the gas stays close to room temperature. A gliding arc starts out like the first and ends like the second, which makes it a great platform for driving chemistry, and a great way to see the trade-offs of plasma chemistry with your own eyes.

It isn't the most efficient way to make ozone. Industrial ozone generators use dielectric barrier discharges, which can reach about 5% ozone by weight from air and about 18% from technical-grade oxygen (Kogelschatz et al., 1999). But the gliding arc shows you the physics, and that's the point of this build.

## The power chain

### Stage 1: the ballast

A fluorescent tube is a gas discharge, and gas discharges have a nasty electrical property: **negative differential resistance**. Once the gas ionizes, its resistance falls as current rises, so connected straight to a voltage source, it will draw more and more current until something burns out. Every discharge lamp needs something in series to limit the current. That something is the ballast.

Old magnetic ballasts were simply a big inductor at 60 Hz. A modern electronic ballast is more interesting:

1. **Rectifier.** The 120 V AC mains is rectified to DC, around 170 V peak. Many ballasts add a power-factor-correction stage that boosts this to several hundred volts.
2. **Inverter.** A half-bridge of two transistors switches that DC back and forth at high frequency, typically in the tens of kilohertz.
3. **Resonant tank.** The output goes through a series inductor and capacitor tuned near the switching frequency. Before the tube strikes, the resonance builds up a high voltage across the capacitor to ignite it. After it strikes, the low impedance of the discharge damps the resonance, and the inductor limits the current.

That last point is why a ballast is such a good driver for a homemade discharge. It was designed from the start to deliver high-frequency power into a negative-resistance plasma without destroying itself or the load.

### Stage 2: the flyback transformer

A ballast can strike a fluorescent tube, but a few hundred volts won't break down an air gap of any useful size. Breaking down air at atmospheric pressure takes roughly 3 kV per millimeter. That is the flyback's job.

A flyback transformer, from the horizontal deflection circuit of a CRT television or monitor, is a step-up transformer wound on a ferrite core. It was designed to run at the TV's line rate, about 15.7 kHz, and to produce the 20 kV or more needed to accelerate the picture tube's electron beam. It has a small primary and a secondary with thousands of turns.

The ferrite core is the reason this pairing works. Ferrite has low losses at tens of kilohertz, where an iron-core transformer would be hopeless, and a high frequency means each cycle needs very little magnetic flux, so a small core can handle real power. The ballast's high-frequency output, connected where the tube used to be, drives the flyback primary right in the range it was built for. The voltage steps up by roughly the turns ratio, and the transformer's leakage inductance, together with the ballast's own inductor, keeps the current limited once the arc forms.

Many modern flybacks have high-voltage rectifier diodes built into the secondary winding, so the output is pulsed DC rather than AC. A gliding arc runs happily on either.

<!-- MARK: note how you connected the flyback primary (existing pins or hand-wound turns on the core), which ballast output terminals you used, and whether your flyback has built-in diodes. -->

<!-- PHOTO: ballast and flyback wiring. -->

## The gliding arc

The electrodes are two thin metal blades that curve away from each other, like a pair of horns. At the bottom, they are closest together, and a gas nozzle blows a jet up through that narrowest gap.

The cycle goes like this:

1. **Breakdown.** The voltage across the narrowest gap rises until the gas breaks down and a short arc forms.
2. **Gliding.** The gas flow (helped by the arc's own heat, which makes it buoyant) pushes the arc up along the diverging electrodes. Its feet slide along the blades and the arc stretches into a long, glowing loop.
3. **Transition.** As the arc lengthens, it loses heat faster than the supply can replace it. Past a critical length, it can no longer stay in thermal equilibrium. The gas cools to around 1000 K while the electrons stay hot, at about 1 eV, or around 11,000 K. Up to 75–80% of the discharge's power can be deposited in this non-equilibrium phase (Fridman et al., 1999).
4. **Extinction and reset.** Eventually the arc is too long to sustain, it goes out, and a new one immediately strikes at the narrowest gap.

That non-equilibrium phase is where the useful chemistry happens. Hot electrons are what break molecular bonds. A cooler gas is what lets fragile products, like ozone, survive.

Before the build, I anodized the aluminum electrode fins. The idea was that a hard oxide layer would slow the erosion and corrosion that a hot arc and a reactive gas mix inflict on bare metal.

<figure>
  <img src="/assets/img/projects/gliding-arc-ozone-generator/02.jpg" alt="A glass beaker of clear liquid on a white stir plate. Aluminum strips hang into the liquid from white, yellow and green alligator clips, with fine bubbles clinging to the metal." loading="lazy" width="1200" height="1600">
  <figcaption>Anodizing the aluminum electrode fins to help them resist erosion and corrosion.</figcaption>
</figure>

<!-- PHOTO (optional): close-up of the arc mid-glide, and the electrode geometry. -->

## How O₂ becomes O₃

### Making it

Ozone formation is a two-step process. First, an energetic electron from the plasma collides with an oxygen molecule and splits it. The O=O bond takes about 5.1 eV to break. In practice the electron excites the molecule into an unstable state, which falls apart into two oxygen atoms:

<p>e⁻ + O₂ → e⁻ + O + O</p>

Each free oxygen atom then combines with an ordinary oxygen molecule. This step needs a third body, M (any nearby molecule, usually N₂ or O₂), to carry away the excess energy. Without it, the newly formed ozone would just fall apart again:

<p>O + O₂ + M → O₃ + M</p>

This reaction gets *slower* as the gas gets hotter, which is the first reason temperature matters so much.

### Losing it

Ozone is fragile, and plenty of processes destroy it:

- **Oxygen atoms** react with ozone: O + O₃ → 2 O₂. If the discharge makes oxygen atoms too densely, they start destroying ozone faster than they create it.
- **Heat** decomposes ozone directly, and this speeds up sharply with temperature. That's why ozone is formed in the cooler gas downstream of the arc, not in its hot core.
- **Nitrogen oxides** are the big one when you run on air.

### Why air is harder than oxygen

Air is 78% nitrogen, and a hot, energetic arc breaks nitrogen apart too. The nitrogen atoms react with oxygen to make nitric oxide (NO), and at higher temperatures oxygen atoms attack N₂ directly (the Zeldovich mechanism, the same chemistry that makes NOx in car engines). Nitric oxide then eats ozone:

<p>NO + O₃ → NO₂ + O₂</p>

and the resulting NO₂ goes on to destroy more. Push the discharge hard enough, and ozone production can collapse entirely. In the ozone-generator industry, this is called **discharge poisoning** (Kogelschatz et al., 1999).

This is the same chemistry I use on purpose in nitrogen-fixation work, where NOx is the product I want. Here, it's the enemy. So the same reactor can be tuned either way:

- **For ozone:** lower power, higher gas flow, a cooler arc, and ideally dry oxygen as the feed gas.
- **For nitrogen oxides:** higher power, slower flow, a hotter arc, and air.

You can actually watch the trade-off happen. At low power, the smell is the sharp, clean smell of ozone. At high power, you start to get the brownish tint and acrid smell of NO₂.

## Measuring it

Ozone is easy to measure with a UV light source and a detector, because it absorbs very strongly in the ultraviolet near 254 nm, the Hartley band. Its absorption cross section there is about 1.15 × 10⁻¹⁷ cm² per molecule. From the Beer–Lambert law, the ozone concentration in a gas cell of path length *L* is:

<p>n = ln(I₀ / I) ÷ (σ · L)</p>

For example, in a 1 cm cell, a decadic absorbance of 0.1 (about 21% of the light absorbed) works out to about 2 × 10¹⁶ ozone molecules per cubic centimeter, or roughly 800 ppm at room temperature and pressure. That is a very high concentration: thousands of times the workplace limit.

<!-- MARK: add your own measurements here if you take them (UV-Vis absorbance, ozone test strips, or a meter), plus anything from optical emission spectroscopy of the arc. -->

## Safety notes

- **Mains voltage is the most dangerous part.** The ballast's input side is directly connected to the mains, and its capacitors can hold a charge after it is unplugged. Work on it only when it is unplugged and discharged.
- **The output can arc a long way.** Tens of kilovolts can jump several centimeters and cause deep burns. Keep the electrodes in an enclosure, keep one hand away from the circuit, and switch power from a distance.
- **Ozone is toxic.** OSHA's workplace limit is 0.1 ppm averaged over 8 hours, and NIOSH lists 5 ppm as immediately dangerous to life or health (OSHA, n.d.). The EPA warns that ozone "can be harmful to health" and that ozone generators sold as air cleaners can push indoor levels past health standards even when used as directed (EPA, n.d.). Run it outdoors or into a fume extractor, never in an occupied room, and don't rely on your nose: ozone deadens your sense of smell.
- **Nitrogen dioxide is toxic too,** and you'll make it whenever you run on air.
- **Protect your eyes.** The arc gives off ultraviolet light.
- **Ozone attacks materials.** It cracks rubber, degrades many plastics and is a strong oxidizer. Use ozone-resistant tubing (such as PTFE or silicone) and keep it away from anything flammable.

This build is one of my favorite ways to show that plasma chemistry isn't abstract. A few salvaged parts, the right geometry, and you can watch energy turn into chemistry in a glowing arc, and smell the result.

## References

Fridman, A., Nester, S., Kennedy, L. A., Saveliev, A., & Mutaf-Yardimci, O. (1999). Gliding arc gas discharge. *Progress in Energy and Combustion Science, 25*(2), 211–231. <https://doi.org/10.1016/S0360-1285(98)00021-5>

Kogelschatz, U., Eliasson, B., & Egli, W. (1999). From ozone generators to flat television screens: History and future potential of dielectric-barrier discharges. *Pure and Applied Chemistry, 71*(10), 1819–1828.

Occupational Safety and Health Administration. (n.d.). *Ozone* [Chemical data]. Accessed December 15, 2026. <https://www.osha.gov/chemicaldata/9>

U.S. Environmental Protection Agency. (n.d.). *Ozone generators that are sold as air cleaners*. Accessed December 15, 2026. <https://www.epa.gov/indoor-air-quality-iaq/ozone-generators-are-sold-air-cleaners>
