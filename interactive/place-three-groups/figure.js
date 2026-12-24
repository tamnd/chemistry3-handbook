/* A2, chapter 11: three groups on the corners of a ring, and the list of the ten suspects. See figure.yaml. */
chbFigure("place-three-groups", (function () {
  var W = 460, H = 330, X = 150, Y = 165, R = 62, LIT = "#1D4ED8";
  /* key: 10 times the way from the OH to the CH3 group plus the way from the OH to the propan-2-yl group, counted along the shorter side */
  var NUMBER = { 15: 1, 12: 2, 21: 3, 24: 4, 25: 5, 14: 6, 31: 7, 13: 8, 32: 9, 23: 10 };
  var NAMES = { 5: "thymol", 6: "carvacrol" };
  function lit(kind) { return kind + ":color-mix(in srgb, " + LIT + " 78%, var(--ink, #1a1a1a))"; }
  function corner(k, r) { var a = (150 - 60 * k) * Math.PI / 180; return [X + r * Math.cos(a), Y - r * Math.sin(a)]; }
  function line(p, q, style) { return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" style="' + style + '"/>'; }
  function word(x, y, s, style) { return '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + (y + 5).toFixed(1) + '"' + (style ? ' style="' + style + '"' : "") + ">" + s + "</text>"; }
  var INK = "stroke:var(--ink, #1a1a1a);stroke-width:1.8";

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (v.oh === v.me || v.oh === v.pr || v.me === v.pr) return { number: 0, large: 0, say: "taken" };
      var a = (v.me - v.oh + 6) % 6, b = (v.pr - v.oh + 6) % 6;
      if (a > 3 || (a === 3 && b > 3)) { a = 6 - a; b = 6 - b; }       // read the ring the other way round
      var n = NUMBER[10 * a + b];
      return { number: n, large: n < 4 ? 3 : n === 4 ? 0 : 2, say: n < 4 ? "row" : n === 4 ? "apart" : "two" };
    },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, q, here, n;
      for (k = 1; k <= 6; k++) {
        out.push(line(corner(k, R), corner(k % 6 + 1, R), INK));
        if (k % 2) out.push(line(corner(k + 0.12, R - 10), corner(k + 0.88, R - 10), INK));
        p = corner(k, 32); out.push(word(p[0], p[1], String(k), "fill:#6B7280"));
        here = [];
        if (v.oh === k) here.push("OH");
        if (v.me === k) here.push("CH₃");
        if (v.pr === k) here.push("CH(CH₃)₂");
        p = corner(k, R); q = corner(k, R + 26);
        out.push(line(p, q, here.length ? INK : "stroke:#6B7280;stroke-width:1.2"));
        q = corner(k, R + 42);
        q[0] += here.length ? (k === 2 || k === 3 ? 1 : k === 1 || k === 4 ? 0 : -1) * 4.2 * (here.join(" ").length - 2) : 0;
        out.push(word(Math.max(q[0], here.length === 3 ? 60 : 46), q[1], here.length ? here.join(" + ") : "H", here.length > 1 ? "fill:#BE123C" : here.length ? "font-weight:bold" : "fill:#6B7280"));
      }
      for (n = 1; n <= 10; n++) {
        k = 28 + (n - 1) * 30;
        if (n === m.number) out.push('<rect x="318" y="' + (k - 13) + '" width="130" height="26" rx="5" style="fill:none;stroke-width:2.2;' + lit("stroke") + '"/>');
        out.push('<text class="lab" x="328" y="' + (k + 5) + '" style="' + (n === m.number ? "font-weight:bold;" + lit("fill") : "") + '">' + n + (NAMES[n] ? "  " + NAMES[n] : "") + "</text>");
      }
      return out.join("");
    }
  };
})());
