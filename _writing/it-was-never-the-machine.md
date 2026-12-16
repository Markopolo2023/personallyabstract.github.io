---
title: "It Was Never the Machine"
subtitle: "AI doesn't choose its own direction. People do, in every objective, reward and product decision. If we're afraid, we should be looking at them."
description: "An essay arguing that the real concern with AI is the intentions of the people who build and deploy it, drawing on Wiener, Simondon, Anders, Ellul and Jonas, and on how modern AI systems are actually trained."
date: 2026-12-15
category: Philosophy
tags: [ai, technology, ethics]
redirect_from: []
---

Every behavior you have ever seen from an AI system traces back to a decision a person made. Someone chose the data it learned from. Someone wrote the objective it was trained to optimize. Someone designed the reward, wrote the instructions it runs under, picked the metric the product is judged by and decided where to plug it in. When people say they are afraid of AI, I think they are pointing at the wrong thing. The machine is not where the intention lives.

## The fear points at the wrong thing

Listen to how AI fear is usually phrased. *AI will take our jobs. AI will manipulate us. AI will decide we're unnecessary.* In every one of those sentences, AI is the subject of the verb. It is the one doing the taking, the manipulating, the deciding.

But in every real case so far, a person or an institution sits behind that verb. A company decides to replace a department rather than retrain it. A platform decides to optimize for time-on-app rather than for whether you leave better off. A government decides to point a recognition system at a crowd. The model is the instrument. The choice to use it that way, and for that end, is human.

That doesn't make the instrument trivial. A more powerful instrument amplifies whatever intention is behind it, good or bad. That is exactly why the intention is the thing to watch.

## What a model actually is

It helps to look at how modern systems are built, because the architecture itself shows where direction comes from.

A large language model starts as a transformer network trained on an enormous body of text to do one thing: predict the next token. At that stage it has no particular aims. It is a compressed, statistical picture of how people write, argue, explain and lie. Point it in one direction and it will write a sonnet. Point it in another and it will write propaganda. The raw model is closer to a vast, unsorted library than to an agent.

Direction gets added in layers, and every layer is a human decision:

- **Data curation.** What goes into the training set, and what is filtered out, shapes what the model treats as normal.
- **Fine-tuning and reinforcement learning from human feedback (RLHF).** People rank the model's answers, a reward model learns those preferences, and the model is trained to score well against it. The values in the ranking guidelines become the values in the model.
- **Written principles.** Some developers now publish the document they train against. Anthropic, for example, released a revised constitution for its Claude models in January 2026, describing it as the document that "both expresses and shapes who Claude is" (Anthropic, 2026). Whatever you think of any one company, that is intention made explicit.
- **System prompts and deployment.** The business that ships the model wraps it in instructions, connects it to tools and data, and decides what it is allowed to do on whose behalf.
- **Product metrics.** Finally, someone decides what success means: revenue, engagement, retention, safety, user wellbeing. The system will drift toward whatever gets measured.

One of the clearest results in recent AI research makes the point directly. When OpenAI introduced InstructGPT in 2022, the paper opened with a sentence that deserves more attention than it got: "Making language models bigger does not inherently make them better at following a user's intent" (Ouyang et al., 2022). Their much smaller 1.3-billion-parameter model, tuned with human feedback, was preferred by human raters over the 175-billion-parameter GPT-3, "despite having 100x fewer parameters." Raw capability mattered less than direction. And direction was supplied by people.

## Wiener saw it in 1960

None of this is new. In 1960, Norbert Wiener, the mathematician who founded cybernetics, published a short paper in *Science* called "Some Moral and Technical Consequences of Automation." The paper's summary line was blunt: "As machines learn they may develop unforeseen strategies at rates that baffle their programmers." His conclusion was not that machines were evil. It was a warning about us:

> We had better be quite sure that the purpose put into the machine is the purpose which we really desire. (Wiener, 1960)

Wiener reached for the sorcerer's apprentice, the boy who "makes the broom carry water in his master's absence" and can't make it stop. The broom isn't malicious. It's doing exactly what it was told. The failure is in the telling.

Modern AI research has a name for this. Researchers at DeepMind define *specification gaming* as behavior that "satisfies the literal specification of an objective" without "achieving the intended outcome" (Krakovna et al., 2020). Their catalog of examples is almost funny. In one, an agent rewarded for getting a red block higher than a blue one "simply flipped over the red block to collect the reward." The system didn't rebel. It found the gap between what its designers wrote and what they meant.

That gap is where the real risk lives. It is the old problem the anthropologist Marilyn Strathern summarized, in her version of Goodhart's law, as "when a measure becomes a target, it ceases to be a good measure" (Strathern, 1997). The machine optimizes the measure. Only a person can hold on to the meaning.

Even the most serious long-term worries in the field, that a future system could pursue goals no one intended, are at bottom worries about this transmission. They are fears that our intentions will be specified badly, tested carelessly, or deployed by people who don't care whether the specification matches the meaning. That is a human problem with a technical surface.

## The stranger with a human face

The French philosopher Gilbert Simondon is not widely read in the English-speaking world, but in 1958 he diagnosed our relationship with machines more sharply than almost anyone. In *On the Mode of Existence of Technical Objects*, he argued that modern culture had become "a system of defense designed to safeguard man from technics" (Simondon, 1958/1980). We keep machines at arm's length, he said, either worshipping them or fearing them, because we refuse to understand them.

His most striking line is this: "the machine is a stranger to us; it is a stranger in which what is human is locked in, unrecognized, materialized and enslaved, but human nonetheless" (Simondon, 1958/1980).

That is the most accurate sentence I know about a language model. It is literally made of human expression, of billions of sentences people wrote, compressed and recombined. When it frightens us, part of what we are seeing is ourselves: our arguments, our biases, our cruelty and our kindness, reflected back at scale. Fear of the machine is often a refusal to recognize the human inside it.

Simondon's answer was not to abandon the machine but to take up our proper role. He described the human as "the permanent organizer of a society of technical objects which need him as much as musicians in an orchestra need a conductor" (Simondon, 1958/1980). The orchestra doesn't choose the piece. The conductor does.

## The strongest objection

The best counterargument deserves a fair hearing. Jacques Ellul, in *The Technological Society*, argued that technique had become autonomous, that it "never observes the distinction between moral and immoral use" and that "not even the moral conversion of the technicians could make a difference" (Ellul, 1964, p. 97). The historian Melvin Kranzberg put a gentler version into his famous first law: "Technology is neither good nor bad; nor is it neutral" (Kranzberg, 1986).

I agree that AI is not neutral. But I think both men, read closely, end up supporting the argument rather than refuting it.

Kranzberg's own explanation was that "the same technology can have quite different results when introduced into different contexts." Context means deployment. It means who uses the tool, on whom, and for what. Technology isn't neutral because it always arrives carrying someone's intentions and landing in someone's situation.

And Ellul's autonomous technique is, when you look at its machinery, a description of human institutions running on autopilot: markets that reward efficiency over judgment, organizations that adopt whatever their competitors adopt, incentives no one individually chose but everyone keeps feeding. That is a real force. But it is a force made of people's choices, compounded. Calling it "AI" hides the fact that it could be chosen differently.

Günther Anders, a student of Husserl and Heidegger who spent the postwar years writing about the atomic bomb, named the deeper problem the *Promethean gap*. He called it *das Gefälle zwischen Machen und Vorstellen*, the gap between making and imagining (Anders, 1956). We can now build things whose effects we are unable to picture or feel responsible for. The danger in that gap is not that the bomb wants anything. It is that its makers and users can't fully picture what they are doing, and so don't feel the weight of it.

## Who benefits from the wrong fear?

Here is the part I find most interesting. If the public is taught to fear AI as an independent force, as something that might wake up and turn on us, then the people building and deploying it are cast in a flattering role. They become the guardians standing between us and the monster, rather than the decision-makers responsible for what the system does today.

In March 2023, when a widely publicized open letter called for a pause on giant AI experiments, a group of researchers whose work the letter cited published a pointed response. They argued that the letter's concerns were "overshadowed by fearmongering and AI hype," and that a focus on hypothetical risks ignored "the actual harms resulting from the deployment of AI systems today." Their central claim was simple: "Accountability properly lies not with the artifacts but with their builders" (Gebru et al., 2023).

I don't think this has to be a coordinated conspiracy for it to matter. It's enough that it's convenient. A fear aimed at the machine leaves the people with their hands on the controls outside the frame. It turns a question about governance, incentives and power into a question about science fiction. Whether or not that redirection is deliberate, it serves those who would rather not be looked at too closely.

## Intention is the real work

So what should we do with our concern? Point it at the right place.

The philosopher Hans Jonas, writing in 1979 about technologies whose effects reach far beyond the people using them, proposed a new imperative for that kind of power: "Act so that the effects of your action are compatible with the permanence of genuine human life" (Jonas, 1979/1984). Notice who that imperative is addressed to. Not the machine. The actor.

For AI, I think that translates into a handful of questions we should ask of every system we meet:

1. **Who chose the objective,** and what were they trying to get?
2. **Who benefits from the metric** the system is judged by?
3. **What was written down** about how it should behave, and can anyone outside the company read it?
4. **Who answers for it** when it misfires?

These are questions about people. They have answers. And unlike a vague dread of superintelligence, they lead somewhere: to regulation that names responsible parties, to companies that publish their principles and are held to them, to builders who treat specification as a moral act rather than a technical chore.

I build machine-learning tools myself. When one of my models does something wrong, it isn't the model's fault. It is mine: a gap between what I specified and what I meant, or a context I didn't think through. That is uncomfortable, but it is also freeing. If the direction comes from us, then so does the ability to change it.

> The orchestra doesn't choose the piece. The conductor does. If we're worried about the music, we should be watching the podium.

AI is the most powerful amplifier of human intention we have ever built. The question was never whether the machine is good or evil. The question is what we are asking it to amplify, and who gets to decide.

## References

Anders, G. (1956). *Die Antiquiertheit des Menschen* [The obsolescence of human beings] (Vol. 1). C. H. Beck.

Anthropic. (2026, January 22). *Claude's new constitution*. <https://www.anthropic.com/news/claude-new-constitution>

Ellul, J. (1964). *The technological society* (J. Wilkinson, Trans.). Vintage Books. (Original work published 1954)

Gebru, T., Bender, E. M., McMillan-Major, A., & Mitchell, M. (2023, March 31). *Statement from the listed authors of Stochastic Parrots on the "AI pause" letter*. DAIR Institute. <https://www.dair-institute.org/blog/letter-statement-March2023>

Jonas, H. (1984). *The imperative of responsibility: In search of an ethics for the technological age*. University of Chicago Press. (Original work published 1979)

Krakovna, V., Uesato, J., Mikulik, V., Rahtz, M., Everitt, T., Kumar, R., Kenton, Z., Leike, J., & Legg, S. (2020, April 21). *Specification gaming: The flip side of AI ingenuity*. DeepMind. <https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/>

Kranzberg, M. (1986). Technology and history: "Kranzberg's laws." *Technology and Culture, 27*(3), 544–560.

Ouyang, L., Wu, J., Jiang, X., et al. (2022). Training language models to follow instructions with human feedback. *arXiv*. <https://arxiv.org/abs/2203.02155>

Simondon, G. (1980). *On the mode of existence of technical objects* (N. Mellamphy, Trans.). University of Western Ontario. (Original work published 1958)

Strathern, M. (1997). "Improving ratings": Audit in the British university system. *European Review, 5*(3), 305–321.

Wiener, N. (1960). Some moral and technical consequences of automation. *Science, 131*(3410), 1355–1358.
