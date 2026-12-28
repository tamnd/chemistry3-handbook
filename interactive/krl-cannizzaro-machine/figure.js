/* F6, chapter 7: twelve gases, and what is in one molecule of each. See figure.yaml. */
chbFigure("krl-cannizzaro-machine", (function () {
  var W = 460, H = 262, GREY = "#6B7280", X0 = 92, UNIT = 3.7;
  // name, name in Vietnamese, shares of the elements in one molecule
  var GAS = [
    ["hydrogen", "hydrogen", {H: 2}],
    ["hydrogen chloride", "hydrogen chloride", {H: 1, Cl: 35.5}],
    ["water", "nước", {H: 2, O: 16}],
    ["ammonia", "ammonia", {H: 3, N: 14}],
    ["oxygen", "oxygen", {O: 32}],
    ["nitrogen", "nitơ", {N: 28}],
    ["chlorine", "chlorine", {Cl: 71}],
    ["carbon monoxide", "carbon monoxide", {C: 12, O: 16}],
    ["carbon dioxide", "carbon dioxide", {C: 12, O: 32}],
    ["ethene", "ethene", {H: 4, C: 24}],
    ["ethanol", "ethanol", {H: 6, C: 24, O: 16}],
    ["diethyl ether", "diethyl ether", {H: 10, C: 48, O: 16}]
  ];
  // element, name, colour, brick
  var ELEMENT = [["H", "hydrogen", "#7B8494", 1], ["C", "carbon", "#4B5563", 12], ["N", "nitrogen", "#2563EB", 14], ["O", "oxygen", "#DC2626", 16], ["Cl", "chlorine", "#2F8F4E", 35.5]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  function weight(gas) { return Object.keys(gas[2]).reduce(function (sum, e) { return sum + gas[2][e]; }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gas = GAS[v.gas], h = gas[2].H || 0, m = weight(gas);
      return { weight: m, times: m / 2, hydrogen: h, say: v.gas === 0 ? "ruler" : h === 0 ? "none" : h === 1 ? "one" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      function bar(x, y, value, hex, brick) {
        out.push('<rect x="' + t.f2(x) + '" y="' + y + '" width="' + t.f2(UNIT * value) + '" height="22" fill="' + hex + '" fill-opacity="0.32" stroke-width="1.2" ' + ink("stroke", hex) + "/>");
        for (var k = 1; brick && k * brick < value - 1e-9; k++) line(x + UNIT * brick * k, y, x + UNIT * brick * k, y + 22, 'stroke-width="1.2" ' + ink("stroke", hex));
      }
      var gas = GAS[v.gas];
      words(8, 20, v.gas + ": " + (vi ? gas[1] : gas[0]), 'font-weight="bold"');
      words(X0 - 8, 48, vi ? "phân tử" : "molecule", 'text-anchor="end"');
      if (v.step === 0) bar(X0, 32, m.weight, GREY, 0);
      else {
        var x = X0;
        ELEMENT.forEach(function (e) { var s = gas[2][e[0]]; if (s) { bar(x, 32, s, e[2], 0); x += UNIT * s; } });
      }
      words(X0 + UNIT * m.weight + 7, 48, t.num(m.weight, m.weight % 1 ? 1 : 0), 'font-weight="bold"');
      line(X0, 28, X0, 240, 'stroke="' + GREY + '" stroke-width="1"');
      ELEMENT.forEach(function (e, k) {
        var y = 78 + 32 * k, s = gas[2][e[0]];
        words(X0 - 8, y + 16, vi && e[0] === "N" ? "nitơ" : e[1], 'text-anchor="end" ' + ink("fill", e[2]));
        if (v.step === 0) { words(X0 + 8, y + 16, "?", ink("fill", GREY)); return; }
        if (!s) { words(X0 + 8, y + 16, vi ? "không có" : "none", ink("fill", GREY)); return; }
        bar(X0, y, s, e[2], v.step === 2 ? e[3] : 0);
        var text = t.num(s, s % 1 ? 1 : 0);
        if (v.step === 2) text += " = " + t.num(s / e[3], 0) + " × " + t.num(e[3], e[3] % 1 ? 1 : 0);
        words(X0 + UNIT * s + 7, y + 16, text, ink("fill", e[2]));
      });
      words(X0, 256, vi ? "cùng một thang cho mọi thanh" : "one scale for all bars", ink("fill", GREY));
      return out.join("");
    },
  };
})());
