/* I3, chapter 12: the screw of three units in space; see figure.yaml. */
chbFigure("helix-of-three-units", (function () {
  var W = 460, H = 300, GRAY = "#475569", GROUP = "#B45309", BLUE = "#1D4ED8", S = 17, X = 260, Y = 150, REPEAT = 649.9123291010198;
  var CHAIN = [[-0.406, -0.703, -6.499], [-0.406, 0.703, -5.873], [-0.406, 0.703, -4.333], [0.812, 0.0, -3.706], [0.812, 0.0, -2.166], [-0.406, -0.703, -1.54], [-0.406, -0.703, 0.0], [-0.406, 0.703, 0.626], [-0.406, 0.703, 2.166], [0.812, 0.0, 2.793], [0.812, 0.0, 4.333], [-0.406, -0.703, 4.959], [-0.406, -0.703, 6.499]];
  var GROUPS = [[-1.664, 1.449, -6.357], [2.087, 0.716, -4.19], [-0.423, -2.165, -2.024], [-1.664, 1.449, 0.142], [2.087, 0.716, 2.309], [-0.423, -2.165, 4.475]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(p, q, hex, wide, dash) { return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function ball(p, r, hex) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", hex) + "/>"; }
  function seen(p, a, b) {
    var x = p[0] * Math.cos(a) - p[1] * Math.sin(a), y = p[0] * Math.sin(a) + p[1] * Math.cos(a);
    return [X + S * x, Y - S * (p[2] * Math.cos(b) + y * Math.sin(b)), p[2] * Math.sin(b) - y * Math.cos(b)];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { long: REPEAT * Math.cos(v.tilt * Math.PI / 180), say: v.tilt === 0 ? "side" : v.tilt === 90 ? "end" : "between" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, todo = [], half = S * m.long / 200;
      var c = CHAIN.map(function (p) { return seen(p, a, b); }), g = GROUPS.map(function (p) { return seen(p, a, b); });
      function bond(p, q) { todo.push([(p[2] + q[2]) / 2 - 0.05, '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke="var(--paper, #fff)" stroke-width="6"/>' + line(p, q, GRAY, 3)]); }
      c.forEach(function (p, k) { if (k) bond(c[k - 1], p); todo.push([p[2], ball(p, 5.5, GRAY)]); });
      g.forEach(function (p, k) { bond(c[2 * k + 1], p); todo.push([p[2], ball(p, 11, GROUP)]); });
      todo.sort(function (p, q) { return p[0] - q[0]; }).forEach(function (p) { out += p[1]; });
      if (half > 12) out += line([160, Y - half], [160, Y + half], BLUE, 2) + line([153, Y - half], [167, Y - half], BLUE, 2) + line([153, Y + half], [167, Y + half], BLUE, 2) + text(148, Y + 5, Math.round(m.long) + " pm", "end");
      out += ball([24, 24], 11, GROUP) + text(42, 29, vi ? "nhóm methyl" : "methyl group", "start") + ball([24, 50], 5.5, GRAY) + text(42, 55, vi ? "carbon của mạch" : "carbon of the chain", "start");
      return out;
    },
  };
})());
