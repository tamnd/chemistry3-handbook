/* P3, chapter 13: argon goes into a balanced ammonia mixture, with fixed walls and under a piston; see figure.yaml. */
chbFigure("argon-two-ways", (function () {
  var W = 420, H = 270, K = 4.896e-5, P = 101.325, ARGON = "#B45309", AMMO = "#0F6868", GAS = "#6B7280";
  // the extent at balance at constant pressure, by halves: one mole of N2, three of H2 and n of argon
  function extent(n) {
    var lo = 0, hi = 1, i, x, s, q;
    for (i = 0; i < 60; i++) {
      x = (lo + hi) / 2; s = 4 - 2 * x + n;
      q = 4 * x * x * s * s / (27 * Math.pow(1 - x, 4) * P * P);
      if (q < K) lo = x; else hi = x;
    }
    return (lo + hi) / 2;
  }
  var X = extent(0), TOTAL = 4 - 2 * X;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function spot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function put(k, x, y, w, h) { return [x + 9 + (w - 18) * ((k * 0.7549 + 0.21) % 1), y + 9 + (h - 18) * ((k * 0.5698 + 0.13) % 1)]; }
  function fill(x, y, w, h, ammo, n) {
    var out = [], k, i = 0, q;
    for (k = 0; k < 14; k++) { q = put(i++, x, y, w, h); out.push(spot(q[0], q[1], 4, GAS)); }
    for (k = 0; k < Math.round(ammo * 14); k++) { q = put(i++, x, y, w, h); out.push(spot(q[0], q[1], 5, AMMO)); }
    for (k = 0; k < Math.round(n * 4); k++) { q = put(k + 31, x, y, w, h); out.push(spot(q[0], q[1], 5, ARGON)); }
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = extent(v.n);
      return { gauge: 100 * (TOTAL + v.n) / TOTAL, a: 2 * X, b: 2 * x, volume: 100 * (4 - 2 * x + v.n) / TOTAL, lost: Math.round(100 * (1 - x / X)), say: v.n > 0 ? "in" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], w = 130, h = 1.0 * m.volume, y = 218 - h;
      out.push(text("lab", 105, 18, vi ? "thành cố định" : "fixed walls"), text("lab", 315, 18, vi ? "áp suất không đổi" : "constant pressure"), seg("grid", 210, 8, 210, 244));
      out.push('<rect fill="none" class="axis" x="40" y="118" width="' + w + '" height="100"/>', fill(40, 118, w, 100, m.a, v.n));
      out.push('<path fill="none" class="axis" d="M250 ' + t.f2(y - 16) + "V218H380V" + t.f2(y - 16) + '"/>', '<rect fill-opacity="0.35" ' + ink("fill", GAS) + ' x="251" y="' + t.f2(y - 8) + '" width="128" height="8"/>', fill(250, y, w, h, m.b, v.n));
      out.push(text("num", 105, 108, t.num(m.gauge, 0) + " atm"), text("num", 315, y - 20, "100 atm"));
      out.push(text("lab", 105, 240, "NH₃: " + t.num(m.a, 3) + " mol"), text("lab", 315, 240, "NH₃: " + t.num(m.b, 3) + " mol"));
      out.push(spot(100, 256, 5, ARGON), text("num", 109, 260, "argon", "start"), spot(172, 256, 5, AMMO), text("num", 181, 260, vi ? "amoniac" : "ammonia", "start"));
      out.push(spot(262, 256, 4, GAS), text("num", 270, 260, vi ? "nitơ, hydro" : "nitrogen, hydrogen", "start"));
      return out.join("");
    },
  };
})());
