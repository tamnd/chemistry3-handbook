p="content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/02-a-few-electrons-and-their-places.md"; s=open(p).read()
a=s.index("*Compare with a count.*"); b=s.index(":::\n\n## Ten degrees")
s=s[:a]+'''*Compare with a count.* In silicon at 300 K, a cubic centimetre has about $10^{10}$ electrons in the conduction band [@wikipediachargecarrierdensity2026; @wikipediadoping2026]. It also has $5 \\times 10^{22}$ atoms, so there is one such electron for five million million atoms. The factor counts seats close to the edge of the band, and $10^{10}/(3.9 \\times 10^{-10})$ says that there are $2.6 \\times 10^{19}$ of them.

*Back.* Take the same number of seats for diamond. Then one electron needs $1/(2.6 \\times 10^{19} \\times 1.1 \\times 10^{-46}) = 3 \\times 10^{26}$ cubic centimetres. That is a diamond with a third of the volume of the Earth. The little current that a real diamond lets through has other reasons, such as foreign atoms.
'''+s[b:]
s=s.replace("*free path*. So a hot","*free path* (@sec:met-drift). So a hot")
s=s.replace("one of the two kinds only, and it has nothing to do with \"faster\". It is the number that grows.","one of the two kinds only, and \"everything moves faster\" is not the reason. It is the number that grows.")
open(p,"w").write(s)
p="content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/chapter.yaml"; s=open(p).read()
s=s.replace("m2-08-check-which-conducts]","m2-08-check-which-conducts, m2-08-one-pair-is-made, m2-08-hole-walks-the-other-way, m2-08-why-the-two, m2-08-two-lines-that-cross, m2-08-twenty-five-powers, m2-08-straight-on-log-paper, m2-08-check-metal-or-not]")
s=s.replace("wikipediamagnesium2026]","wikipediamagnesium2026, wikipediachargecarrierdensity2026, wikipediadoping2026, wikipediaresistivityphysics2026]")
open(p,"w").write(s)
