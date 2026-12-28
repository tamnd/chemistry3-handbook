/* T4, chapter 11: how long the first material stays in the bottles. See figure.yaml. */
chbFigure("share-that-comes-back", (function () {
  var W = 460, H = 290, BLUE = "#1E5FB8", RED = "#B91C1C", X0 = 50, X1 = 340, Y0 = 226, Y1 = 40, MOST = 10, STEP = 1;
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
  function still(n, loss) { return 100 * Math.pow(1 - loss / 100, n); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = still(v.rounds, v.loss);
      return { still: s, fresh: v.loss, times: 100 / v.loss, say: v.rounds === 0 ? "start" : s >= 50 ? "much" : s >= 10 ? "some" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = frame();
      out += text(8, 18, vi ? "vật liệu đầu còn lại, phần trăm" : "first material still there, in percent", "start") + text((X0 + X1) / 2, Y0 + 40, vi ? "số vòng" : "rounds");
      out += path(function (n) { return still(n, v.loss); }, BLUE, 1.2);
      for (k = 0; k <= MOST; k++) out += dot(k, still(k, v.loss), 3, BLUE);
      out += dot(v.rounds, m.still, 6, BLUE) + part(100 - v.loss, 0, BLUE) + part(100, 100 - v.loss, RED);
      return out + text(402, Y1 - 8, vi ? "mới, mỗi vòng" : "new, each round", "middle", RED) + text(402, Y0 + 18, vi ? "quay về" : "comes back", "middle", BLUE);
    },
  };
})());
