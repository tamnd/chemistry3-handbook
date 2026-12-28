/* I3, chapter 4: the iron walks round a ring of five, one corner at each step. For each hydrogen atom the bar shows the share of the stations so far in each kind of place:
   at the corner with the iron, beside it, far away. See figure.yaml. */
chbFigure("ring-that-walks", (function () {
  var W = 440, H = 290, KIND = ["#FDBA74", "#93C5FD", "#CBD5E1"], X = 112, Y = 122, R = 48;

  function far(j, at) { var d = (((j - at) % 5) + 5) % 5; return Math.min(d, 5 - d); }     // 0 at the iron, 1 beside it, 2 far away
  function shares(j, steps) {
    var n = [0, 0, 0];
    for (var k = 0; k <= steps; k += 1) n[far(j, k)] += 1;
    return n.map(function (x) { return x / (steps + 1); });
  }
  function point(j, r) { var a = (90 - 72 * j) * Math.PI / 180; return [X + r * Math.cos(a), Y - r * Math.sin(a)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(0, v.steps);
      return { at: 100 * s[0], beside: 100 * s[1], away: 100 * s[2], say: v.steps === 0 ? "start" : (v.steps + 1) % 5 === 0 ? "equal" : v.steps < 5 ? "first" : "later" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', j, k;
      function line(a, b, cls) { return '<line class="' + cls + '" x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '"/>'; }
      function text(x, y, words, anchor, dark) {
        return '<text class="lab" text-anchor="' + anchor + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (dark ? ' style="fill:#1a1a1a"' : "") + ">" + words + "</text>";
      }
      for (j = 0; j < 5; j += 1) out += line(point(j, R), point((j + 1) % 5, R), "stick") + line(point(j, R), point(j, R + 30), "stick");
      for (j = 0; j < 5; j += 1) {
        var p = point(j, R + 34);
        out += '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="13" fill="' + KIND[far(j, v.steps)] + '" stroke="#1a1a1a"/>' + text(p[0], p[1] + 5, j + 1, "middle", true);
      }
      var fe = point(v.steps % 5, 17);
      out += line(fe, point(v.steps % 5, R), "stick") + '<circle cx="' + t.f2(fe[0]) + '" cy="' + t.f2(fe[1]) + '" r="16" fill="#CBD2DA" stroke="#1a1a1a"/>' +
        text(fe[0], fe[1] + 5, "Fe", "middle", true);
      /* the bars, from the bottom: at the iron, beside it, far away */
      for (j = 0; j < 5; j += 1) {
        var x = 238 + 38 * j, y = 205, s = shares(j, v.steps);
        for (k = 0; k < 3; k += 1) {
          var h = 160 * s[k];
          y -= h;
          if (h > 0) out += '<rect x="' + x + '" y="' + t.f2(y) + '" width="26" height="' + t.f2(h) + '" fill="' + KIND[k] + '" stroke="#1a1a1a"/>';
        }
        out += text(x + 13, 224, j + 1, "middle");
      }
      out += text(327, 34, vi ? "phần thời gian đến nay" : "share of the time so far", "middle");
      (vi ? ["ở đỉnh có sắt", "bên cạnh", "ở xa"] : ["at the iron", "beside it", "far away"]).forEach(function (words, i) {
        out += '<circle cx="' + (60 + 128 * i) + '" cy="262" r="8" fill="' + KIND[i] + '" stroke="#1a1a1a"/>' + text(74 + 128 * i, 267, words, "start");
      });
      return out;
    },
  };
})());
