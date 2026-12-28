/* E4, chapter 12: take, wander, drop, and what happens when one step is missing; see figure.yaml. */
chbFigure("take-wander-drop", (function () {
  var W = 460, H = 270, X = 16, R = 336, MID = (X + R) / 2, SEA = 44, LOW = 164, END = 256, CU = "#A64B12", ST = "#7C7467", WA = "#2F6FB3";
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function dot(x, y, open) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="4" style="fill:' + (open ? "var(--paper, #fff)" : ink(CU)) + ";stroke:" + ink(CU) + ';stroke-width:1.4"/>';
  }
  function field(y, h, hex, share) { return '<rect x="' + X + '" y="' + y + '" width="' + (R - X) + '" height="' + h + '" style="fill:' + hex + ";fill-opacity:" + share + '"/>'; }
  function places() { // 48 even places in the rock, always the same
    var p = [], i;
    for (i = 1; i <= 48; i++) p.push([X + 9 + (R - X - 18) * ((0.5 + 0.7548776662466927 * i) % 1), LOW + 9 + (END - LOW - 18) * ((0.5 + 0.5698402909980532 * i) % 1)]);
    return p;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = { rock: 48, way: 0, place: 0, sea: 0, say: "start" };
      if (v.missing === 1) { m.say = "not-taken"; return m; }
      if (v.step === 1) return m;
      if (v.missing === 2) { m.say = "not-carried"; return m; }
      m.rock = 8;
      if (v.step === 2) { m.way = 40; m.say = "wander"; return m; }
      if (v.missing === 3) { m.sea = 40; m.say = "not-dropped"; return m; }
      m.place = 40; m.say = "ore";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = places(), i, r, j, k = 0, n;
      out += field(18, SEA - 18, WA, 0.3) + field(SEA, LOW - SEA, ST, 0.14) + field(LOW, END - LOW, ST, 0.32);
      if (v.missing !== 2) { // the stream, from the rock to the sea
        out += '<path d="M' + (X + 24) + " " + (END - 12) + "L" + (MID - 24) + " " + (END - 46) + "L" + (MID - 14) + " " + (LOW - 12) + "L" + (MID - 12) + " " + SEA + "L" + (MID + 12) + " " + SEA + "L" + (MID + 14) + " " + (LOW - 12) + "L" + (MID + 24) + " " + (END - 46) + "L" + (R - 24) + " " + (END - 12) + "L" + MID + " " + (END - 28) + 'z" style="fill:' + WA + ';fill-opacity:.24"/>';
      }
      for (i = 0; i < 48; i++) {
        if (m.rock === 48) out += dot(p[i][0], p[i][1], m.say === "not-carried" && i % 6 !== 0);
        else if (i % 6 === 0) out += dot(p[i][0], p[i][1]);
      }
      for (i = 0; i < m.way; i++) out += dot(MID + (i % 2 ? -5 : 5) + Math.sin(3 * i), SEA + 6 + (END - 34 - SEA - 6) * i / 39);
      for (r = 0; r < 9; r++) {
        n = r ? 6 * r : 1;
        for (j = 0; j < n && k < m.place; j++, k++) out += dot(MID + 10.5 * r * Math.cos(6.283185307 * j / n + 0.2 * r), 100 + 10.5 * r * Math.sin(6.283185307 * j / n + 0.2 * r));
      }
      for (i = 1; i <= m.sea; i++) out += dot(X + 7 + (R - X - 14) * ((0.5 + 0.6180339887 * i) % 1), 24 + 14 * ((0.5 + 0.7548776662 * i) % 1));
      out += text("lab", R + 8, 36, vi ? "biển" : "sea", "start") + text("num", W - 8, 36, "" + m.sea, "end");
      out += text("lab", R + 8, 90, vi ? "một chỗ" : "one place", "start") + text("num", W - 8, 90, "" + m.place, "end");
      out += text("lab", R + 8, 140, vi ? "trên đường" : "on the way", "start") + text("num", W - 8, 140, "" + m.way, "end");
      out += text("lab", R + 8, 214, vi ? "trong đá" : "in the rock", "start") + text("num", W - 8, 214, "" + m.rock, "end");
      return out;
    }
  };
})());
