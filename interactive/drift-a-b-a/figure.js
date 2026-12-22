/* F3, chapter 4: ball A, ball B and ball A again on a balance whose zero walks up by the same step from each weighing to the
   next. The masses are made up: A 20.00 g, B 20.10 g. The still picture is figs/F3/f3-04-drift-a-b-a.py. */
chbFigure("drift-a-b-a", (function () {
  var W = 400, H = 250, READ = "#4C7391", LATER = "#8A5A00", MEAN = "#B3471B", A = 20, B = 20.1, ZERO = 0.04;
  var X = { 1: 90, 2: 210, 3: 330 }, Y0 = 212, Y1 = 34, LOW = 20, HIGH = 20.3;

  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, more) {
    return '<line x1="' + t2(x1) + '" y1="' + t2(y1) + '" x2="' + t2(x2) + '" y2="' + t2(y2) + '" style="' + ink("stroke", colour) + '" ' + (more || "") + "/>";
  }
  function t2(x) { return x.toFixed(2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = A + ZERO, two = B + ZERO + v.step, three = A + ZERO + 2 * v.step;
      return { one: one, two: two, three: three, quick: two - one, good: two - (one + three) / 2,
        say: v.step === 0 ? "still" : v.step < 0.1 ? "walks" : "equal" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", mid = (m.one + m.three) / 2;
      [20, 20.1, 20.2, 20.3].forEach(function (y) {
        out.push('<line class="grid" x1="44" y1="' + t2(Y(y)) + '" x2="388" y2="' + t2(Y(y)) + '"/>');
        out.push(text("num", 40, Y(y) + 3.5, t.num(y, 1), "end"));
      });
      out.push('<line class="axis" x1="44" y1="' + Y0 + '" x2="388" y2="' + Y0 + '"/>');
      [1, 2, 3].forEach(function (k) { out.push(text("num", X[k], Y0 + 14, k)); });
      out.push(text("lab", 388, Y0 + 30, vi ? "lần cân" : "weighing", "end"));
      out.push(text("lab", 6, 16, vi ? "số hiện trên cân (g)" : "display (g)", "start"));
      out.push(line(X[1], Y(m.one), X[3], Y(m.three), READ, 'stroke-dasharray="5 4"'));
      out.push(line(X[2], Y(mid) - 5, X[2], Y(m.two) + 5, MEAN, 'stroke-width="2"'));
      out.push(text("lab", X[2] + 8, (Y(mid) + Y(m.two)) / 2 + 4, t.num(m.good, 2) + " g", "start", MEAN));
      out.push('<circle fill="none" cx="' + X[2] + '" cy="' + t2(Y(mid)) + '" r="4.5" style="' + ink("stroke", READ) + '"/>');
      [[1, m.one, "A", READ], [2, m.two, "B", LATER], [3, m.three, "A", READ]].forEach(function (q) {
        out.push('<circle cx="' + X[q[0]] + '" cy="' + t2(Y(q[1])) + '" r="5" style="' + ink("fill", q[3]) + '"/>');
        out.push(text("lab", X[q[0]], Y(q[1]) - 11, q[2] + " " + t.num(q[1], 2), "middle", q[3]));
      });
      return out.join("");
    },
  };
})());
