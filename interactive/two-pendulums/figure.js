/* F1, chapter 9: two pendulums on a slack string, and the places of both against the time. */
chbFigure("two-pendulums", (function () {
  var W = 420, H = 300, FIRST = "#2F6690", SECOND = "#B3471B", A = 6, WS = Math.sqrt(19.6), WD = Math.sqrt(20.46);
  function places(t, start) {
    var s = Math.cos(WS * t), d = Math.cos(WD * t);
    if (start === 2) return [A * s, A * s];
    if (start === 3) return [A * d, -A * d];
    return [A * (s + d) / 2, A * (s - d) / 2];
  }
  function sizes(t, start) {
    if (start > 1) return [A, A];
    var h = (WD - WS) * t / 2;
    return [A * Math.abs(Math.cos(h)), A * Math.abs(Math.sin(h))];
  }
  function cut(d) { return Math.round(1e4 * d) / 1e4; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "time" },
    model: function (v) {
      var z = sizes(v.time, v.start);
      return { first: cut(z[0]), second: cut(z[1]), say: v.start > 1 ? "mode" : z[1] < 1.2 ? "first" : z[0] < 1.2 ? "second" : "both" };
    },
    draw: function (v, m, t) {
      var x = places(v.time, v.start), hang = [150, 270], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', j, k, y, q, path;
      var line = function (a, b, c, d, cls, extra) {
        return '<line class="' + cls + '" x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '" ' + (extra || "") + "/>";
      };
      out += '<path class="line" d="M60 12 L150 24 L270 24 L360 12" fill="none"/>';
      for (j = 0; j < 2; j++) {
        q = 7 * x[j];
        y = 24 + Math.sqrt(110 * 110 - q * q);
        out += line(hang[j], 24, hang[j], 146, "grid") + line(hang[j], 24, hang[j] + q, y, "line") +
          '<circle cx="' + t.f2(hang[j] + q) + '" cy="' + t.f2(y) + '" r="10" fill="' + (j ? SECOND : FIRST) + '"/>';
      }
      var X = function (s) { return 34 + s * 360 / 70; };
      for (j = 0; j < 2; j++) {
        y = 190 + 54 * j;
        out += line(34, y, 394, y, "grid");
        for (path = "", k = 0; k <= 1400; k++) path += (k ? "L" : "M") + t.f2(X(k / 20)) + " " + t.f2(y - 3.6 * places(k / 20, v.start)[j]);
        out += '<path d="' + path + '" fill="none" stroke="' + (j ? SECOND : FIRST) + '" stroke-width="1"/>' +
          '<text class="lab" x="16" y="' + (y + 4) + '" text-anchor="middle" style="fill:' + (j ? SECOND : FIRST) + '">' + (j + 1) + "</text>";
      }
      for (k = 0; k <= 70; k += 10) out += line(X(k), 268, X(k), 272, "line") + '<text class="num" x="' + t.f2(X(k)) + '" y="285" text-anchor="middle">' + k + (k === 70 ? " s" : "") + "</text>";
      out += line(X(v.time), 164, X(v.time), 268, "line", 'stroke-dasharray="4 3"');
      return out;
    },
  };
})());
