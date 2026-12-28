/* I3, chapter 1: a d cloud of iron between two rings. x, y and z are the axes of the molecule, z goes from ring to ring. See figure.yaml. */
chbFigure("step-through-the-overlap", (function () {
  var S = chbSpace, W = 440, H = 330, PLUS = "#1D4ED8", MINUS = "#C2410C", LONG = 1.25;
  var WIDE = 1.44 / (2 * Math.sin(Math.PI / 5)), HIGH = Math.sqrt(2.064 * 2.064 - WIDE * WIDE), Q = Math.sqrt(3), K = Math.SQRT1_2;
  var FORM = [
    function (x, y, z) { return Q * x * z; }, function (x, y, z) { return Q * y * z; }, function (x, y, z) { return (3 * z * z - 1) / 2; },
    function (x, y) { return Q / 2 * (x * x - y * y); }, function (x, y) { return Q * x * y; }];
  var WAYS = [
    [[K, 0, K], [-K, 0, -K], [K, 0, -K], [-K, 0, K]], [[0, K, K], [0, -K, -K], [0, K, -K], [0, -K, K]], [[0, 0, 1], [0, 0, -1]],
    [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]], [[K, K, 0], [-K, -K, 0], [K, -K, 0], [-K, K, 0]]];
  var WAVE = [[1, Math.cos, -1], [1, Math.sin, -1], [0, Math.cos, 1], [2, Math.cos, 1], [2, Math.sin, 1]];   // planes, cos or sin, the sign below
  var UP = '<tspan dy="-4" style="font-size:8px">2</tspan>', NAME = ["xz", "yz", "z" + UP, "x" + UP + '<tspan dy="4">−y</tspan>' + UP, "xy"];

  function put(p, o) { return S.place([p[1], p[2], p[0]], o, true); }

  function hull(pts) {
    pts = pts.slice().sort(function (a, b) { return a.x - b.x || a.y - b.y; });
    function half(row) {
      var out = [];
      row.forEach(function (p) {
        while (out.length > 1) {
          var a = out[out.length - 2], b = out[out.length - 1];
          if ((b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x) > 0) break;
          out.pop();
        }
        out.push(p);
      });
      return out.slice(0, -1);
    }
    return half(pts).concat(half(pts.reverse()));
  }

  function shape(pts, sign, f2) {
    var hue = sign > 0 ? PLUS : MINUS;
    return '<polygon points="' + pts.map(function (p) { return f2(p.x) + "," + f2(p.y); }).join(" ") + '" fill="' + hue + '" fill-opacity="0.55" stroke="' + hue +
      '" stroke-width="1.2"/>';
  }

  function lobe(form, way, o) {                                 // the surface where the distance is the value of the cloud, for one lobe
    var help = [0.3, 0.5, 0.81], u, v, pts = [put([0, 0, 0], o)], sign = form(way[0], way[1], way[2]);
    u = [way[1] * help[2] - way[2] * help[1], way[2] * help[0] - way[0] * help[2], way[0] * help[1] - way[1] * help[0]];
    var n = Math.hypot(u[0], u[1], u[2]);
    u = u.map(function (x) { return x / n; });
    v = [way[1] * u[2] - way[2] * u[1], way[2] * u[0] - way[0] * u[2], way[0] * u[1] - way[1] * u[0]];
    for (var a = 0; a <= 90; a += 6) {
      for (var b = 0; b < 360; b += 15) {
        var c = Math.cos(a * Math.PI / 180), s = Math.sin(a * Math.PI / 180), cb = Math.cos(b * Math.PI / 180), sb = Math.sin(b * Math.PI / 180);
        var d = [0, 1, 2].map(function (k) { return c * way[k] + s * (cb * u[k] + sb * v[k]); }), g = form(d[0], d[1], d[2]);
        if (g * sign <= 0) continue;
        pts.push(put(d.map(function (x) { return LONG * Math.abs(g) * x; }), o));
      }
    }
    return hull(pts);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = WIDE / 2.064, c = HIGH / 2.064, k = v.cloud - 1;
      return { value: [Q * s * c, Q * s * c, (3 * c * c - 1) / 2, Q / 2 * s * s, Q / 2 * s * s][k], planes: WAVE[k][0], say: k < 2 ? "strong" : k === 2 ? "middle" : "weak" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 4, scale: 56 }, i = v.cloud - 1, out = [], form = FORM[i], wave = WAVE[i];
      WAYS[i].forEach(function (w) { out.push({ z: 0.6 * put(w, o).z, svg: shape(lobe(form, w, o), form(w[0], w[1], w[2]), t.f2) }); });
      if (i === 2) {                                            // the ring round the middle, in short pieces
        for (var a = 0; a < 360; a += 15) {
          var piece = [[0.2, a], [0.6, a], [0.6, a + 15], [0.2, a + 15]].map(function (q) {
            return put([q[0] * Math.cos(q[1] * Math.PI / 180), q[0] * Math.sin(q[1] * Math.PI / 180), 0], o);
          });
          out.push({ z: piece[1].z, svg: '<polygon points="' + piece.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="' + MINUS +
            '" fill-opacity="0.55"/>' });
        }
      }
      [1, -1].forEach(function (up) {                           // the ring clouds with the same pattern: their size and sign on the side of iron
        var at = [], share = [];
        for (var k = 0; k < 5; k += 1) {
          var b = 2 * Math.PI * k / 5;
          at.push([WIDE * Math.cos(b), WIDE * Math.sin(b), HIGH * up]);
          share.push(wave[1](wave[0] * b) * (up > 0 ? 1 : wave[2]));
        }
        at.forEach(function (p, k) {
          var a = put(p, o), q = put(at[(k + 1) % 5], o);
          out.push({ z: (a.z + q.z) / 2, svg: S.line([a.x, a.y], [q.x, q.y], "stick", t.f2) });
          [1, -1].forEach(function (side) {                     // side 1 looks at iron
            var g = share[k] * side, mid = put([p[0], p[1], p[2] - 0.3 * up * side], o);
            if (Math.abs(g) < 0.02) return;
            var r = 13 * Math.sqrt(Math.abs(g)), hue = g > 0 ? PLUS : MINUS;
            out.push({ z: mid.z + 0.01, svg: '<circle cx="' + t.f2(mid.x) + '" cy="' + t.f2(mid.y) + '" r="' + t.f2(r) + '" fill="' + hue + '" fill-opacity="0.55" stroke="' + hue +
              '" stroke-width="1"/>' });
          });
        });
      });
      var fe = put([0, 0, 0], o);
      out.push({ z: 0, svg: '<circle class="fill-ink" cx="' + t.f2(fe.x) + '" cy="' + t.f2(fe.y) + '" r="3"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + '<text class="lab" x="12" y="24">d<tspan class="sub it" dy="3" style="font-size:10px">' + NAME[i] +
        '</tspan></text><circle cx="16" cy="' + (H - 16) + '" r="6" fill="' + PLUS + '" fill-opacity="0.55" stroke="' + PLUS + '"/><text class="num" x="27" y="' + (H - 12) +
        '">+</text><circle cx="52" cy="' + (H - 16) + '" r="6" fill="' + MINUS + '" fill-opacity="0.55" stroke="' + MINUS + '"/><text class="num" x="63" y="' + (H - 12) + '">−</text>';
    },
  };
})());
