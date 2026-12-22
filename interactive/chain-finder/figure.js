/* F4, chapter 8: the way between two ends of 4-ethyl-3-methylheptane, and its carbons. The numbers are in figure.yaml. The still
   twin is figs/F4/f4-08-chain-finder.py. */
chbFigure("chain-finder", (function () {
  var W = 400, H = 230, L = 42, MARK = "#0F6868", ENDINK = "#BE123C";
  // structures/4-ethyl-3-methylheptane.yaml: each carbon after the first hangs on an earlier one, in a direction in degrees
  var ROOT = [0, 1, 2, 3, 3, 5, 6, 5, 8, 9], DEG = [0, 210, 90, 150, 30, 90, 30, -30, 30, -30], ENDS = [1, 4, 7, 10];
  var AT = place();

  function place() {
    var p = [null, [150, 172]], n, a;
    for (n = 2; n <= 10; n++) {
      a = DEG[n - 1] * Math.PI / 180;
      p.push([p[ROOT[n - 1]][0] + L * Math.cos(a), p[ROOT[n - 1]][1] - L * Math.sin(a)]);
    }
    return p;
  }
  function near(n) {
    var out = [], m;
    for (m = 1; m <= 10; m++) if (ROOT[m - 1] === n || ROOT[n - 1] === m) out.push(m);
    return out;
  }
  function way(a, b, before) {
    if (a === b) return [a];
    var ms = near(a), i, rest;
    for (i = 0; i < ms.length; i++) if (ms[i] !== before) {
      rest = way(ms[i], b, a);
      if (rest) return [a].concat(rest);
    }
    return null;
  }
  function most() {
    var n = 0;
    ENDS.forEach(function (a) { ENDS.forEach(function (b) { n = Math.max(n, way(a, b, 0).length); }); });
    return n;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = way(ENDS[v.a - 1], ENDS[v.b - 1], 0).length;
      return { length: n, left: 10 - n, say: v.a === v.b ? "same" : n === most() ? "longest" : "shorter" };
    },
    draw: function (v, m, t) {
      var w = way(ENDS[v.a - 1], ENDS[v.b - 1], 0), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, p, q, d;
      function line(a, b, more) {
        return "<line " + more + ' x1="' + AT[a][0].toFixed(1) + '" y1="' + AT[a][1].toFixed(1) + '" x2="' + AT[b][0].toFixed(1) + '" y2="' + AT[b][1].toFixed(1) + '"/>';
      }
      for (n = 1; n < w.length; n++) out.push(line(w[n - 1], w[n], 'stroke-width="15" stroke-linecap="round" stroke-opacity="0.25" ' + ink("stroke", MARK)));
      for (n = 2; n <= 10; n++) out.push(line(ROOT[n - 1], n, 'class="axis" stroke-width="1.6"'));
      w.forEach(function (a, i) {
        out.push("<circle " + ink("fill", MARK) + ' cx="' + AT[a][0].toFixed(1) + '" cy="' + AT[a][1].toFixed(1) + '" r="8"/>');
        out.push('<text class="num" text-anchor="middle" fill="#fff" style="fill:var(--paper, #fff)" x="' + AT[a][0].toFixed(1) + '" y="' + (AT[a][1] + 3.6).toFixed(1) + '">' + (i + 1) + "</text>");
      });
      ENDS.forEach(function (a, i) {
        p = AT[a]; q = AT[near(a)[0]]; d = [(p[0] - q[0]) / L, (p[1] - q[1]) / L];
        out.push('<text class="lab" text-anchor="middle" ' + ink("fill", ENDINK) + ' x="' + (p[0] + 20 * d[0]).toFixed(1) + '" y="' + (p[1] + 20 * d[1] + 4.5).toFixed(1) + '">' + "ABCD".charAt(i) + "</text>");
      });
      return out.join("");
    },
  };
})());
