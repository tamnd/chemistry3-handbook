/* M2, chapter 11: a hill between two places, the energy kT beside it on the same scale, and the hops in one second on a ladder of powers of ten.
   Model with 1e13 tries in a second. The still twin is m2-11-tries-and-hops in figs/M2/m2-11-hills.py. */
chbFigure("tries-and-hops", (function () {
  var W = 440, H = 330, KB = 8.617333e-5, FOOT = 262, UP = 175, X0 = 26, WIDE = 116, AXIS = 345, TOP = 34, LOW = 296;
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function hill(x, e) { var u = (x - X0 - 22) / WIDE; return FOOT - UP * e * (1 - Math.cos(2 * Math.PI * u)) / 2; }
  function rung(log) { return LOW - (LOW - TOP) * (log + 13) / 26; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var part = v.e / (KB * v.t) / Math.LN10, hops = 13 - part;
      return { tries: part, hops: hops, kt: 1000 * KB * v.t, say: hops < 0 ? "rare" : hops < 10 ? "busy" : "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [], x, k, y;
      function word(x, y, s, a) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "start") + '">' + s + "</text>"; }
      for (x = X0; x <= X0 + WIDE + 44; x += 2) p.push(x + "," + hill(x, v.e).toFixed(1));
      out += '<polyline fill="none" stroke-width="2.8" ' + mix("stroke", "#0F6868") + ' points="' + p.join(" ") + '"/>';
      out += '<circle cx="' + (X0 + 22) + '" cy="' + (FOOT - 9) + '" r="8" ' + mix("fill", "#C2410C") + "/>";
      out += word(X0 + 22 + WIDE / 2, hill(X0 + 22 + WIDE / 2, v.e) - 10, t.num(v.e, 2) + " eV", "middle");
      y = UP * KB * v.t;
      out += '<rect x="214" y="' + (FOOT - y).toFixed(1) + '" width="26" height="' + y.toFixed(1) + '" fill-opacity="0.75" ' + mix("fill", "#BE123C") + "/>";
      out += word(227, FOOT - y - 10, "<tspan font-style=\"italic\">kT</tspan>", "middle") + word(227, FOOT + 20, t.num(v.t, 0) + " K", "middle");
      out += word(X0 + 22, FOOT + 20, vi ? "nút" : "place", "middle") + word(X0 + 22 + WIDE, FOOT + 20, vi ? "nút" : "place", "middle");
      out += '<line x1="' + AXIS + '" y1="' + TOP + '" x2="' + AXIS + '" y2="' + LOW + '" stroke="#6B7280" stroke-width="1.2"/>' + word(W - 10, 16, vi ? "số bước nhảy trong một giây" : "hops in one second", "end");
      for (k = -12; k <= 12; k += 4) {
        out += '<line x1="' + (AXIS - 4) + '" y1="' + rung(k).toFixed(1) + '" x2="' + (AXIS + 4) + '" y2="' + rung(k).toFixed(1) + '" stroke="#6B7280" stroke-width="1"/>';
        out += word(AXIS + 12, rung(k) + 5, k === 0 ? "1" : '10<tspan font-size="75%" dy="-5">' + (k < 0 ? "\u2212" : "") + Math.abs(k) + "</tspan>");
      }
      y = rung(Math.max(-13, m.hops));
      return out + '<polygon points="' + (AXIS - 5) + "," + y.toFixed(1) + " " + (AXIS - 20) + "," + (y - 7).toFixed(1) + " " + (AXIS - 20) + "," + (y + 7).toFixed(1) + '" ' + mix("fill", "#B45309") + "/>";
    }
  };
})());
