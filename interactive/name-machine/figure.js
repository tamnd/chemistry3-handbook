/* F4, chapter 8: the name of a heptane with an ethyl group and one or two methyl groups, built from the places of the groups. The
   words and the checks are in figure.yaml. The still twin is figs/F4/f4-08-name-machine.py. */
chbFigure("name-machine", (function () {
  var W = 400, H = 220, L = 44, N = 7, MARK = "#0F6868", COUNT = "#B45309", SIDE = "#1D4ED8";

  function up(a, b) { return a - b; }
  function less(a, b) {
    for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] < b[i] ? 1 : -1;
    return 0;
  }
  // the numbers of the groups when the chain is counted in this direction: 1 from the left, -1 from the right
  function count(v, dir) {
    var turn = function (k) { return dir === 1 ? k : N + 1 - k; }, methyl = [turn(v.m)];
    if (v.k > 1) methyl.push(turn(v.k));
    methyl.sort(up);
    return { ethyl: turn(v.e), methyl: methyl, all: methyl.concat([turn(v.e)]).sort(up) };
  }
  function direction(v) {
    var a = count(v, 1), b = count(v, -1), first = less(a.all, b.all);
    if (first !== 0) return first;
    return a.ethyl <= b.ethyl ? 1 : -1;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var way = count(v, direction(v)), other = count(v, -direction(v)), say = v.k > 1 ? "two" : less(way.all, other.all) === 0 && way.ethyl !== other.ethyl ? "tie" : "one";
      if (v.k > 1 && v.e === v.m && v.m === v.k) say = "full";
      return { carbons: v.k > 1 ? 11 : 10, ethyl: way.ethyl, low: way.methyl[0], high: way.methyl[way.methyl.length - 1], say: say };
    },
    draw: function (v, m) {
      var dx = L * Math.cos(Math.PI / 6), x0 = (W - dx * (N - 1)) / 2, dir = direction(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function at(k) { return [x0 + dx * (k - 1), k % 2 ? 86 : 108]; }
      function line(p, q, more) {
        return "<line " + more + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
      }
      function group(k, long, lean) {
        var p = at(k), s = k % 2 ? -1 : 1, q = [p[0] + lean * L * 0.5, p[1] + s * L * (lean ? 0.866 : 1)], pen = 'stroke-width="2.6" stroke-linecap="round" ' + ink("stroke", long ? COUNT : SIDE), side = lean || 1;
        out.push(line(p, q, pen));
        if (long) out.push(line(q, [q[0] + side * L * 0.866, q[1] + s * L * (lean ? 0 : 0.5) + (lean ? s * L * 0.2 : 0)], pen));
      }
      var here = {}, k, p, s, list = [[v.e, true], [v.m, false]];
      if (v.k > 1) list.push([v.k, false]);
      list.forEach(function (g) { (here[g[0]] = here[g[0]] || []).push(g[1]); });
      for (k = 1; k <= N; k++) {
        (here[k] || []).forEach(function (long, i, all) { group(k, long, all.length === 1 ? 0 : all.length === 2 ? (i ? -1 : 1) : [1, -1, 0][i]); });
      }
      for (k = 1; k <= N; k++) {
        p = at(k); s = k % 2 ? -1 : 1;
        if (k > 1) out.push(line(at(k - 1), p, 'class="axis" stroke-width="1.8"'));
        out.push('<text class="num" text-anchor="middle" ' + ink("fill", MARK) + ' x="' + p[0].toFixed(1) + '" y="' + (p[1] - s * 13 + 4).toFixed(1) + '">' + (dir === 1 ? k : N + 1 - k) + "</text>");
      }
      var words = m.say === "full" ? "✗" : m.ethyl + "-ethyl-" + (v.k > 1 ? m.low + "," + m.high + "-dimethyl" : m.low + "-methyl") + "heptane";
      out.push('<text class="lab" text-anchor="middle" ' + ink("fill", m.say === "full" ? "#BE123C" : MARK) + ' x="' + W / 2 + '" y="210">' + words + "</text>");
      return out.join("");
    },
  };
})());
