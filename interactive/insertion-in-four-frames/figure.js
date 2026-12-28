/* M1, chapter 11: four frames of an insertion at a metal; see figure.yaml. */
chbFigure("insertion-in-four-frames", (function () {
  var W = 460, H = 280, METAL = "#86198F", NEW = "#1D4ED8", GRAY = "#4B5563", RED = "#BE123C", M = [230, 222];
  var LEFT = [170, 172], RIGHT = [290, 172];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, extra) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function dot(p, hex) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="8.5" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", hex) + "/>"; }
  function bond(p, q, hex, dash) { return line(p[0], p[1], q[0], q[1], ' stroke-width="3" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "")); }
  function twice(p, q) {
    var d = Math.hypot(q[0] - p[0], q[1] - p[1]), x = 4 * (q[1] - p[1]) / d, y = -4 * (q[0] - p[0]) / d;
    return bond([p[0] + x, p[1] + y], [q[0] + x, q[1] + y], NEW) + bond([p[0] - x, p[1] - y], [q[0] - x, q[1] - y], NEW);
  }
  function path(list, hex) {
    var k, s = "";
    for (k = 1; k < list.length; k++) s += bond(list[k - 1], list[k], hex);
    return s;
  }
  function hole(p) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="19" fill="none" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", RED) + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { carbon: v.step === 4 ? 6 : 4, say: ["comes", "lies", "goes", "free"][v.step - 1] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', chain, a, b, s = v.step;
      chain = s === 4 ? [[290, 121], [250, 91], [250, 48], [210, 24]] : [LEFT, [177, 121], [149, 81], [177, 41]];
      if (s < 3) out += bond(M, LEFT, GRAY);
      if (s === 1) { a = [310, 38]; b = [310, 84]; out += twice(a, b) + bond([307, 104], [298, 138], GRAY) + '<path d="M291 136L305 140L295 149Z" ' + ink("fill", GRAY) + "/>"; }
      if (s === 2) { a = [274, 150]; b = [308, 184]; out += bond(M, [291, 167], NEW, true) + twice(a, b); }
      if (s === 3) { a = [239, 112]; b = [288, 160]; out += bond(M, LEFT, GRAY, true) + bond(M, b, NEW, true) + bond(a, LEFT, NEW, true) + bond(a, b, NEW); }
      if (s === 4) { a = chain[0]; b = RIGHT; out += bond(M, b, NEW) + bond(a, b, NEW) + bond(a, chain[1], NEW); chain = chain.slice(1); }
      out += path(chain, GRAY);
      chain.forEach(function (p) { out += dot(p, GRAY); });
      out += dot(a, NEW) + dot(b, NEW);
      if (s === 1) out += hole(RIGHT);
      if (s === 4) out += hole(LEFT);
      out += '<circle cx="' + M[0] + '" cy="' + M[1] + '" r="21" ' + ink("fill", METAL) + "/>" + text(M[0], 264, vi ? "kim loại" : "metal");
      out += text(18, 26, s + ". " + (vi ? ["Monomer tới", "Nằm vào chỗ", "Chen vào", "Lại trống"] : ["It comes", "It lies down", "It goes in", "Free again"])[s - 1], "start");
      if (s === 1) out += text(320, 177, vi ? "chỗ trống" : "empty place", "start") + text(328, 66, vi ? "monomer" : "monomer", "start");
      if (s === 4) out += text(142, 177, vi ? "chỗ trống" : "empty place", "end");
      out += text(s === 4 ? 270 : 130, s === 4 ? 60 : 86, vi ? "mạch" : "chain", s === 4 ? "start" : "end");
      return out;
    },
  };
})());
