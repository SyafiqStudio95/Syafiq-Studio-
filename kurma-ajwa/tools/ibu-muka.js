    // REVEAL = the frame where the voice says "Ibu.", D = scene length
    const S = (sel, vars, t) => tl.set(sel, vars, t);
    S("#ibu-happy, #ibu-lids, #ibu-puff, #ibu-h0, #ibu-h1, #ibu-h2, #ibu-dr0, #ibu-dr1, #ibu-dr2", {opacity: 0}, 0);
    S("#ibu-blush", {opacity: 0.35}, 0);
    tl.fromTo("#ibu-box", {y: 90, scale: 0.9}, {y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)"}, 0);
    // tired sway + breathing
    tl.fromTo("#ibu-head", {rotation: -2.5, y: 0, svgOrigin: "400 560"}, {rotation: 2.5, y: 7, svgOrigin: "400 560", duration: 0.95, ease: "sine.inOut", yoyo: true, repeat: 3}, 0);
    // steam from the kitchen
    [0, 1].forEach((i) => [0, 1, 2].forEach((k) => {
      const t = i * 0.35 + k * 1.2;
      tl.fromTo("#ibu-st" + i, {opacity: 0, y: 50}, {opacity: 0.55, y: 0, duration: 0.5, ease: "sine.out", immediateRender: k === 0}, t);
      tl.to("#ibu-st" + i, {opacity: 0, y: -50, duration: 0.6, ease: "sine.in"}, t + 0.5);
    }));
    // eyes: glance to the table, away, back to us
    tl.to("#ibu-iris", {x: 13, y: 4, duration: 0.18, ease: "power3.out"}, 0.95);
    tl.to("#ibu-iris", {x: -13, y: 4, duration: 0.22, ease: "power3.inOut"}, 1.75);
    tl.to("#ibu-iris", {x: 0, y: 0, duration: 0.2, ease: "power3.out"}, 2.75);
    tl.to("#ibu-brows", {y: -10, duration: 0.2, ease: "power2.out"}, 0.95);
    tl.to("#ibu-brows", {y: 0, duration: 0.3, ease: "power2.inOut"}, 2.0);
    [0.6, 1.62, 2.65, 3.3].forEach((t) => { S("#ibu-eyes", {opacity: 0}, t); S("#ibu-lids", {opacity: 1}, t); S("#ibu-eyes", {opacity: 1}, t + 0.12); S("#ibu-lids", {opacity: 0}, t + 0.12); });
    // a small sigh
    S("#ibu-mouth", {opacity: 0}, 2.0); S("#ibu-puff", {opacity: 1}, 2.0); S("#ibu-puff", {opacity: 0}, 2.5); S("#ibu-mouth", {opacity: 1}, 2.5);
    // sweat
    [["#ibu-dr0", 0.2], ["#ibu-dr1", 0.75], ["#ibu-dr2", 1.3], ["#ibu-dr0", 1.85], ["#ibu-dr1", 2.4]].forEach(([s, t]) => {
      tl.fromTo(s, {opacity: 0, y: -8, scale: 0.4, transformOrigin: "50% 0%"}, {opacity: 1, y: 6, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false}, t);
      tl.to(s, {y: 150, duration: 0.8, ease: "power2.in"}, t + 0.3);
      tl.to(s, {opacity: 0, duration: 0.15, ease: "none"}, t + 0.95);
    });
    // "Ibu." : she smiles
    S("#ibu-tired, #ibu-worry", {opacity: 0}, REVEAL); S("#ibu-happy", {opacity: 1}, REVEAL);
    tl.to("#ibu-blush", {opacity: 0.8, duration: 0.25, ease: "power2.out"}, REVEAL);
    tl.to("#ibu-brows", {y: -14, duration: 0.2, ease: "back.out(2)"}, REVEAL);
    tl.fromTo("#ibu-all", {scale: 1, svgOrigin: "400 800"}, {scale: 1.06, svgOrigin: "400 800", duration: 0.35, ease: "back.out(2.4)", immediateRender: false}, REVEAL);
    ["#ibu-h0", "#ibu-h1", "#ibu-h2"].forEach((s, i) => {
      tl.fromTo(s, {opacity: 0, scale: 0.2, y: 50, transformOrigin: "50% 50%"}, {opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false}, REVEAL + 0.08 + i * 0.09);
    });
    tl.to("#ibu-box", {y: 1300, duration: 0.24, ease: "power3.in"}, D - 0.26);
