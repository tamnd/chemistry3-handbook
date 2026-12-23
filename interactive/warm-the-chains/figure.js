/* E1, chapter 10: six plastics are warmed, with the cup, the chains and the thermometer; see figure.yaml.
   The still picture is figs/E1/e1-10-warm-the-chains.py. */
chbFigure("warm-the-chains", (function () {
  var W = 400, H = 220, CHAIN = "#0F766E", RED = "#B91C1C", MELT = "#7E22CE", LO = -120, HI = 260;
  // name, where the tangle gets soft, where the crystals melt (or none), and 1 when there are crystals enough to hold the shape
  var LIST = [["PET", 75, 253, 0], ["HDPE", -110, 128, 1], ["PVC", 80, null, 0], ["PP", -20, 163, 1], ["PS", 100, null, 0], ["PLA", 62, 160, 0]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(d, w, hex, more) { return '<path d="' + d + '" fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (more || "") + "/>"; }
  function minus(n) { return n < 0 ? "\u2212" + -n : "" + n; }
  function up(t) { return 186 - (150 * (t - LO)) / (HI - LO); }
  // a chain through the frame, a soft wave with a size of its own
  function wave(i, loose) {
    var d = "", k, x, y;
    for (k = 0; k <= 48; k++) {
      x = 156 + 2.4 * k + (5 + 5 * loose) * Math.sin(0.9 * k + 2.1 * i);
      y = 52 + 12.5 * i + (5 + 6 * loose) * Math.sin(0.42 * k + 1.7 * i) + 4 * Math.sin(1.1 * k + i * i);
      d += (k ? "L" : "M") + Math.min(279, Math.max(149, x)).toFixed(1) + " " + Math.min(178, Math.max(44, y)).toFixed(1);
    }
    return d;
  }
  function block(x, y) {
    var d = "", k;
    for (k = 0; k < 6; k++) d += "M" + (x + 5 * k) + " " + y + "v34";
    return '<rect class="bg" x="' + (x - 3) + '" y="' + (y - 3) + '" width="31" height="40"/>' + line(d, 2, MELT);
  }
  var CUP = {
    frozen: "M28 92L38 180H82L92 92", bends: "M44 104C26 128 32 160 38 180H84C92 160 96 142 122 134", melts: "M14 180C24 166 38 168 60 167C84 166 98 170 110 180Z" };
  CUP.held = CUP.frozen;
  CUP.breaks = CUP.melts;
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = LIST[v.k - 1];
      return { over: v.t - p[1], say: p[0] === "PVC" && v.t > 150 ? "breaks" : v.t < p[1] ? "frozen" : p[2] !== null && v.t >= p[2] ? "melts" : p[3] ? "held" : "bends" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", p = LIST[v.k - 1], i, loose = v.t >= p[1] ? 1 : 0, solid = p[2] !== null && v.t < p[2];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 60, 28, p[0]), line(CUP[m.say === "bends" && p[2] === null && m.over >= 80 ? "melts" : m.say], 3, "#374151"), line("M8 181H128", 1.2, "#71717A"));
      out.push(text("num", 60, 206, vi ? "chiếc cốc" : "the cup"), text("num", 214, 206, m.say === "breaks" ? (vi ? "các mạch đứt gãy" : "the chains fall apart") : loose ? (vi ? "các mạch trượt đi" : "the chains move") : vi ? "các mạch đứng yên" : "the chains stay"));
      out.push('<rect x="146" y="38" width="136" height="146" fill="none" stroke-width="1.2" ' + ink("stroke", "#52525B") + "/>");
      for (i = 0; i < 10; i++) out.push(line(wave(i, loose), 1.5, CHAIN, loose ? m.say === "breaks" ? ' stroke-dasharray="3 7"' : ' stroke-dasharray="7 3"' : ""));
      if (solid) {
        out.push(block(160, 52));
        if (p[3]) out.push(block(236, 66), block(176, 128), block(238, 134));
      }
      // the thermometer, with an open mark for the soft point and a full one for the melting point
      out.push('<rect x="312" y="30" width="12" height="160" rx="6" fill="none" stroke-width="1.4" ' + ink("stroke", "#52525B") + "/>");
      out.push('<rect x="315" y="' + up(v.t).toFixed(1) + '" width="6" height="' + (189 - up(v.t)).toFixed(1) + '" rx="3" fill="' + RED + '"/>');
      out.push('<circle cx="334" cy="' + up(p[1]).toFixed(1) + '" r="5" fill="none" stroke-width="2" ' + ink("stroke", CHAIN) + "/>", text("num", 343, up(p[1]) + 4, (vi ? "mềm " : "soft ") + minus(p[1]), "start"));
      if (p[2] !== null) out.push('<circle cx="334" cy="' + up(p[2]).toFixed(1) + '" r="5" fill="' + MELT + '"/>', text("num", 343, up(p[2]) + 4, (vi ? "chảy " : "melt ") + minus(p[2]), "start"));
      out.push(text("num", 318, 206, minus(v.t) + " °C"));
      return out.join("");
    },
  };
})());
