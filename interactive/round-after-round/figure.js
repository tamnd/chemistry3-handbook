/* T4, chapter 11: para-xylene leaves in rounds. See figure.yaml. */
chbFigure("round-after-round", (function () {
  var W = 460, H = 290, GREEN = "#0F766E", GREY = "#6B7280", X0 = 50, X1 = 340, Y0 = 226, Y1 = 40, MOST = 12, STEP = 2, PARA = 0.24;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(n) { return X0 + n / MOST * (X1 - X0); }
  function Y(p) { return Y0 - p / 100 * (Y0 - Y1); }
  function path(f, hex, wide) {
    for (var k = 0, pts = []; k <= MOST; k++) pts.push(X(k).toFixed(1) + "," + Y(f(k)).toFixed(1));
    return '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function dot(n, p, r, hex) { return '<circle cx="' + X(n).toFixed(1) + '" cy="' + Y(p).toFixed(1) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function part(y1, y0, hex) { return '<rect x="382" y="' + Y(y1).toFixed(1) + '" width="40" height="' + (Y(y0) - Y(y1)).toFixed(1) + '" fill-opacity="0.7" ' + ink("fill", hex) + "/>"; }
  function frame() {
    var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
    for (k = 0; k <= MOST; k += STEP) out += line(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 18, String(k));
    for (k = 0; k <= 100; k += 20) out += line(X0 - 4, Y(k), X0, Y(k)) + text(X0 - 8, Y(k) + 4, String(k), "end");
    return out + line(X0, Y0, X1 + 8, Y0) + line(X0, Y0, X0, Y1 - 8);
  }
  function out100(n, s) { return 100 * (1 - Math.pow(1 - s, n)); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = PARA * v.catch / 100, o = out100(v.rounds, s);
      return { out: o, left: 100 - o, need: Math.ceil(Math.log(0.1) / Math.log(1 - s)), loop: 1 / s, say: v.rounds === 0 ? "start" : o < 50 ? "few" : o < 90 ? "most" : "done" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = PARA * v.catch / 100, k, out = frame();
      out += text(8, 18, vi ? "đã ra dưới dạng para, phần trăm" : "left as para, in percent", "start") + text((X0 + X1) / 2, Y0 + 40, vi ? "số vòng" : "rounds");
      out += path(function (n) { return out100(n, PARA); }, GREY, 1) + path(function (n) { return out100(n, s); }, GREEN, 2.2);
      for (k = 0; k <= v.rounds; k++) out += dot(k, out100(k, s), 3, GREEN);
      out += dot(v.rounds, m.out, 6, GREEN) + part(m.out, 0, GREEN) + part(100, m.out, GREY);
      return out + text(402, Y1 - 8, vi ? "còn đi vòng" : "still going round", "middle", GREY) + text(402, Y0 + 18, vi ? "đã ra" : "has left", "middle", GREEN);
    },
  };
})());
