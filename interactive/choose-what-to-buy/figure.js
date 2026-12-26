/* A1, chapter 13: four sources of doubt in percent, one of them made better, and the total as the root of the sum of the squares. */
chbFigure("choose-what-to-buy", (function () {
  var W = 420, H = 300, U = [0.3, 0.6, 0.1, 0.4], INK = ["#7C3AED", "#0369A1", "#57606A", "#0F766E"];
  var NAME = { en: ["iodine", "end point", "glass", "repeats"], vi: ["iodine", "điểm cuối", "thuỷ tinh", "lặp lại"] };
  var X0 = 44, X1 = 404, Y0 = 256, Y1 = 158, LOW = 0.4, TOP = 0.85, BAR = 96, LONG = 330;

  function root(u) { return Math.sqrt(u.reduce(function (s, a) { return s + a * a; }, 0)); }
  function better(step, times) { return U.map(function (a, i) { return i === step - 1 ? a / times : a; }); }
  function X(k) { return X0 + (X1 - X0) * (k - 1) / 9; }
  function Y(u) { return Y0 - (Y0 - Y1) * (u - LOW) / (TOP - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = better(v.step, v.times), total = root(u), today = root(U), floor = root(U.filter(function (a, i) { return i !== v.step - 1; }));
      var largest = u.indexOf(Math.max.apply(null, u)) === v.step - 1;
      return { total: total, gain: 100 * (1 - total / today), floor: floor,
        say: v.times === 1 ? "today" : today - floor < 0.02 ? "nothing" : total - floor < 0.01 ? "floor" : largest ? "good" : "next" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, u = better(v.step, v.times), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", ink = INK[v.step - 1];
      function text(a, b, s, at, kind) { out.push('<text class="' + (kind || "lab") + '" x="' + f2(a) + '" y="' + f2(b) + '" text-anchor="' + (at || "start") + '">' + s + "</text>"); }
      function bar(y, now, was, colour, name, on) {
        text(BAR - 8, y + 12, name, "end");
        out.push('<rect x="' + BAR + '" y="' + y + '" width="' + f2(LONG * was) + '" height="15" fill="none" stroke="' + colour + '" stroke-dasharray="3 3"/>');
        out.push('<rect x="' + BAR + '" y="' + y + '" width="' + f2(LONG * now) + '" height="15" fill="' + colour + '" fill-opacity="' + (on ? 0.85 : 0.4) + '" stroke="' + colour + '"/>');
        text(BAR + LONG * was + 6, y + 12, t.num(now, 2), "start", "num");
      }
      u.forEach(function (a, i) { bar(6 + 21 * i, a, U[i], INK[i], NAME[vi ? "vi" : "en"][i], i === v.step - 1); });
      bar(96, m.total, root(U), "#1F2328", vi ? "tổng" : "total", true);
      text(X0 - 30, 142, vi ? "tổng, %" : "total, %");
      for (k = 5; k <= 8; k++) {
        out.push('<path class="grid" d="M' + X0 + " " + f2(Y(k / 10)) + "H" + X1 + '"/>');
        text(X0 - 6, Y(k / 10) + 4, t.num(k / 10, 1), "end", "num");
      }
      for (k = 1; k <= 10; k++) { out.push('<path class="tick" d="M' + f2(X(k)) + " " + Y0 + 'v4"/>'); text(X(k), Y0 + 16, k, "middle", "num"); }
      out.push('<path class="axis" d="M' + X0 + " " + (Y1 - 6) + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<path class="ref" d="M' + X0 + " " + f2(Y(m.floor)) + "H" + X1 + '"/>');
      for (k = 0; k <= 90; k++) d += (k ? "L" : "M") + f2(X(1 + k / 10)) + " " + f2(Y(root(better(v.step, 1 + k / 10))));
      out.push('<path fill="none" stroke="' + ink + '" stroke-width="2.4" d="' + d + '"/>');
      out.push('<circle cx="' + f2(X(v.times)) + '" cy="' + f2(Y(m.total)) + '" r="6" fill="' + ink + '" stroke="#FFFFFF" stroke-width="1.5"/>');
      text(X1, Y(m.floor) + 15, vi ? "mức sàn" : "floor", "end");
      text((X0 + X1) / 2, H - 8, vi ? "tốt lên bao nhiêu lần" : "times better", "middle");
      return out.join("");
    },
  };
})());
