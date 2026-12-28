/* P2, chapter 3: a closed path of four steps on the ladder of enthalpy. The start is graphite and oxygen, the end is
   carbon dioxide, and the reader chooses one station for the way out and one for the way back. Heights in kJ/mol from
   thermo/nbs270.yaml. The sums are added up from the four steps, not set to zero. */
chbFigure("hess-loop", (function () {
  var W = 440, H = 290, TEAL = "#0F6868", IN = "#0284C7", OUT = "#B45309", END = -393.51;
  var STATIONS = [["C(g) + 2 O(g)", 1215.02], ["C(g) + O2(g)", 716.68], ["C(graphite) + 2 O(g)", 498.34],
    ["CO(g) + O(g)", 138.65], ["C(diamond) + O2(g)", 1.9], ["CO(g) + ½ O2(g)", -110.52]];

  function y(h) { return 216 - 0.132 * h; }
  function round(x) { x = Math.round(x * 100) / 100; return x === 0 ? 0 : x; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function name(s) { return s.replace(/O2/g, 'O<tspan dy="3" font-size="8">2</tspan><tspan dy="-3">\u200b</tspan>'); }
  function signed(x) { return (x < 0 ? "\u2212" : "+") + Math.abs(x).toFixed(2); }
  function text(c, x, yy, s, anchor, more) {
    return '<text class="' + c + '" x="' + x + '" y="' + yy.toFixed(1) + '" text-anchor="' + anchor + '"' + (more || "") + ">" + s + "</text>";
  }
  function rung(x0, x1, h, words, below) {
    return '<line x1="' + x0 + '" y1="' + y(h).toFixed(1) + '" x2="' + x1 + '" y2="' + y(h).toFixed(1) + '" stroke-width="3" ' + ink("stroke", TEAL) + "/>" +
      text("lab", (x0 + x1) / 2, y(h) + (below ? 15 : -6), name(words), "middle");
  }
  function step(xa, ha, xb, hb, n, part) {   // an arrow from one rung to the next, with its number at a part of the way
    var ya = y(ha), yb = y(hb), g = Math.atan2(yb - ya, xb - xa), colour = hb > ha ? IN : OUT;
    var tip = [0, 0.42, -0.42].map(function (d, k) {
      return k ? (xb - 9 * Math.cos(g + d)).toFixed(1) + "," + (yb - 9 * Math.sin(g + d)).toFixed(1) : xb + "," + yb.toFixed(1);
    });
    var cx = xa + part * (xb - xa), cy = ya + part * (yb - ya);
    return '<line x1="' + xa + '" y1="' + ya.toFixed(1) + '" x2="' + (xb - 6 * Math.cos(g)).toFixed(1) + '" y2="' + (yb - 6 * Math.sin(g)).toFixed(1) +
      '" stroke-width="1.8" ' + ink("stroke", colour) + '/><polygon points="' + tip.join(" ") + '" ' + ink("fill", colour) + "/>" +
      '<circle cx="' + cx.toFixed(1) + '" cy="' + cy.toFixed(1) + '" r="7.5" fill="' + colour + '"/><text font-size="10" fill="#fff" x="' + cx.toFixed(1) + '" y="' +
      (cy + 3.6).toFixed(1) + '" text-anchor="middle">' + n + "</text>";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = STATIONS[v.out - 1][1], b = STATIONS[v.back - 1][1];
      var there = a + (END - a), home = (b - END) + (0 - b);
      return { there: round(there), home: round(home), loop: round(there + home),
        say: v.out === v.back ? "same" : v.out === 1 || v.back === 1 ? "atoms" : v.out === 2 && v.back === 6 ? "start" : "other" };
    },
    draw: function (v, m, t) {
      var a = STATIONS[v.out - 1], b = STATIONS[v.back - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var far = v.out !== v.back;
      out.push(rung(4, 112, 0, "C(graphite) + O2(g)"), rung(346, 434, END, "CO2(g)", true));
      out.push(rung(166, 292, a[1], a[0], far && a[1] < b[1]));
      if (far) out.push(rung(166, 292, b[1], b[0], b[1] < a[1]));
      if (far) out.push(step(346, END, 292, b[1], 3, 0.48), step(166, b[1], 112, 0, 4, 0.62));
      out.push(step(112, 0, 166, a[1], 1, 0.74), step(292, a[1], 346, END, 2, 0.24));
      out.push(text("lab", 4, 34, "H (kJ/mol)", "start"));
      // the four steps as a sum, in the order of the arrows
      [a[1], END - a[1], b[1] - END, -b[1]].forEach(function (h, k) {
        var x = 12 + 88 * k, colour = h > 0 ? IN : OUT;
        out.push('<circle cx="' + x + '" cy="11" r="7.5" fill="' + colour + '"/><text font-size="10" fill="#fff" x="' + x + '" y="14.6" text-anchor="middle">' + (k + 1) + "</text>",
          '<text font-size="12" x="' + (x + 12) + '" y="15" ' + ink("fill", colour) + ">" + signed(h) + "</text>");
      });
      out.push('<text font-size="12" x="' + (W - 4) + '" y="15" text-anchor="end" ' + ink("fill", TEAL) + ">= " + m.loop.toFixed(2) + "</text>");
      return decimals(out.join(""), t);
    },
  };
})());
