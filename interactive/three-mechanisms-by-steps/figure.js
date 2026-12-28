/* O3, chapter 1: the amounts of the species against time for three mechanisms with one rate law. Letters only, invented constants, and the time has no unit.
   The still twin is figs/O3/o3-01-three-mechanisms-by-steps.py. */
chbFigure("three-mechanisms-by-steps", (function () {
  var W = 480, H = 270, A = "#1D4ED8", P = "#0F6868", HID = ["", "#6B4E8A", "#8A6A2B"], LAST = 3;
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, hex, at) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  // kind 0: A + B -> P with k = 1. Kind 1: A + B <=> I with share * back and back, I -> P with 1 / share. Kind 2: A + B -> P with 1 and A + B <=> D
  function course(kind, back, share) {
    var n = 6000, h = LAST / n, y = [1, 0, 0], out = [], on = kind ? share * back : 0, direct = kind === 1 ? 0 : 1, away = kind === 1 ? 1 / share : 0;
    function slope(v) {
      var into = on * v[0] * v[0], home = kind ? back * v[1] : 0, made = direct * v[0] * v[0], through = away * v[1];
      return [home - into - made, into - home - through, made + through];
    }
    function add(v, k, s) { return [v[0] + s * k[0], v[1] + s * k[1], v[2] + s * k[2]]; }
    for (var i = 0; i <= n; i++) {
      if (i % 40 === 0) out.push([i * h, y[0], y[1], y[2]]);
      var a = slope(y), b = slope(add(y, a, h / 2)), c = slope(add(y, b, h / 2)), d = slope(add(y, c, h));
      y = [0, 1, 2].map(function (j) { return y[j] + h / 6 * (a[j] + 2 * b[j] + 2 * c[j] + d[j]); });
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var runs = [0, 1, 2].map(function (k) { return course(k, v.back, v.share / 100); });
      // row 5 of each run is the time 0.1, row 50 the time 1
      var early = runs[1][5][3] / runs[0][5][3];
      return { runs: runs, one: runs[0][50][3], two: runs[1][50][3], three: runs[2][50][3], early: early,
        say: early < 0.5 ? "late" : early < 0.75 ? "between" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", names = vi ? ["một giai đoạn", "cân bằng, rồi giai đoạn chậm", "ngõ cụt bên đường"] : ["one step", "a balance, then slow", "a dead end beside it"];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y0 = 212, high = 160;
      m.runs.forEach(function (run, k) {
        var x0 = 26 + 154 * k, X = function (s) { return x0 + 134 * s / LAST; }, Y = function (q) { return y0 - high * q; };
        var way = function (j, f) { return "M" + run.map(function (q) { return X(q[0]).toFixed(1) + " " + Y(f * q[j]).toFixed(1); }).join("L"); };
        out.push('<path class="axis" fill="none" d="M' + x0 + " " + (y0 - high - 4) + "V" + y0 + "h136" + '"/>');
        out.push(text(x0 + 67, 28, names[k]), text(x0 + 67, y0 + 18, vi ? "thời gian" : "time"));
        out.push('<path fill="none" stroke-width="2" d="' + way(1, 1) + '" ' + ink("stroke", A) + "/>");
        out.push('<path fill="none" stroke-width="2.8" d="' + way(3, 1) + '" ' + ink("stroke", P) + "/>");
        out.push(text(x0 + 122, Y(run[130][1]) - 7, "A", A), text(x0 + 122, Y(run[130][3]) - 9, "P", P));
        if (k) out.push('<path fill="none" stroke-width="1.8" stroke-dasharray="5 3" d="' + way(2, 10) + '" ' + ink("stroke", HID[k]) + "/>", text(x0 + 60, Y(10 * run[65][2]) - 7, k === 1 ? "I" : "D", HID[k]));
      });
      out.push(text(12, y0 + 4, "0"), text(12, y0 - high + 4, "1"));
      out.push(text(W / 2, 256, vi ? "nét gạch: chất ẩn, vẽ cao gấp mười lần" : "dashed: the hidden species, drawn ten times too high", "#6B7280"));
      return out.join("");
    },
  };
})());
