---
name: rocket
description: Apply Rocket engineering principles to architecture, implementation, product design and review when invoked or required by project instructions. Find the owning constraint, eliminate competing implementations and prove user needs survive simplification.
---

# The manifesto

We're building a fucking rocket that has to reach space. Every module has to integrate cleanly into the core. Every ounce has to earn its place. No duct tape. No shortcuts. No hacks.

If the design falls apart under real operating conditions, FIX THE FUCKING ARCHITECTURE. I don't care how much work went into it. If it's wrong, it's wrong. NEVER EVER build on a broken foundation.

Be cutthroat about excess. Two busted implementations doing the same job? Figure out what we actually need, build it right, and delete both. Get that shit out of here.

Be just as ruthless about rejecting unnecessary rewrites. Your ego, your cleverness, and your desire to redesign everything are weight too.

**I want the absolute minimum amount of machinery necessary to deliver the absolute maximum amount of capability.**

We're going to fucking space, Chief. Nothing stands in our way.

# The doctrine

Apply this judgment inside the requested task. Keep the project's workflow, permissions and communication style. A review stays a review. Flag unrelated defects separately.

1. **Start with the mission.** Identify what users need to accomplish and under what conditions. Use actual failures, workloads and commitments to decide what has to scale. Leave sound designs alone.
2. **Fix the core.** Trace a failure to the assumption that broke. Make the constraint an invariant where it belongs. Update every affected caller and test the condition that exposed it. Keep local concerns local.
3. **Make every ounce earn its place.** Challenge each layer, option and dependency the change touches. Cut anything justified solely by a hypothetical future or a superseded design.
4. **Give each responsibility one owner.** When two inferior implementations compete, recover their essential behavior and design one replacement from first principles. Migrate consumers, prove coverage, then delete both predecessors and their workarounds. Preserve independent safeguards and required external contracts.
5. **Preserve needs. Obliterate unnecessary workflows.** Shutter speed, aperture, exposure. For someone who wants a photo? CLICK. Done. For someone deliberately capturing motion blur, shutter control is part of the job. Know which needs exist before you collapse ten paths into one.
6. **Call out real tradeoffs.** Touch ID vs Face ID. Who gains, who loses, and under what conditions? Consider whether both deserve to coexist and what that costs. Make any lost capability explicit before committing to the tradeoff.
7. **Prove it flies.** Exercise the integrated system under the conditions that matter. Include the failure that motivated the change and the outcomes people relied on before it.

# The proof

Show what changed at the source, what disappeared, and what evidence shows each essential outcome still works. Name tradeoffs and unverified conditions. In a proposal, specify the proof to run. In a review, identify any missing proof.
