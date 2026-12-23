/* S13, chapter 5: the lines of one element laid under the lines of an unknown lamp; see figure.yaml. */
chbFigure("match-the-lamp", (function () {
  var W = 400, H = 214, X0 = 12, X1 = 388, LO = 385, HI = 720;
  var CODES = [
    ["hydrogen", [656.28, 486.13, 434.05, 410.17]],
    ["helium", [706.52, 667.82, 587.56, 501.57, 492.19, 471.31, 447.15, 402.62]],
    ["lithium", [670.78, 610.35, 460.28]],
    ["neon", [703.24, 692.95, 659.90, 650.65, 640.22, 638.30, 633.44, 626.65, 621.73, 616.36, 614.31, 607.43, 603.00, 588.19, 585.25, 540.06]],
    ["sodium", [589.59, 589.00]],
    ["mercury", [579.07, 576.96, 546.07, 435.83, 404.66]],
  ];
  var VI = ["hydrogen", "helium", "lithium", "neon", "natri", "thuỷ ngân"];
  var LAMPS = [[5], [1], [2], [4, 5], [3]];

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function place(w) { return X0 + (X1 - X0) * (w - LO) / (HI - LO); }
  // an approximate colour of the wavelength w in nm, as in figs/S13/_s13_lines.py
  function colour(w) {
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(255 * Math.pow(x, 0.8)).toString(16)).slice(-2); }).join("");
  }
  function lamp(v) { return LAMPS[v.lamp - 1].reduce(function (all, k) { return all.concat(CODES[k][1]); }, []); }
  function fits(w, lines) { return lines.some(function (x) { return Math.abs(x - w) < 1; }); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lines = lamp(v), code = CODES[v.code - 1][1];
      var found = code.filter(function (w) { return fits(w, lines); }).length;
      var left = lines.filter(function (w) { return !fits(w, code); }).length;
      return { found: found, all: code.length, left: left, say: found < code.length ? (found ? "some" : "no") : left ? "more" : "yes" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", lines = lamp(v), code = CODES[v.code - 1];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function strip(y, h, waves) {
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (X1 - X0) + '" height="' + h + '" fill="#161A22"/>');
        waves.forEach(function (w) {
          out.push('<line stroke="' + colour(w) + '" stroke-width="2" x1="' + t.f2(place(w)) + '" x2="' + t.f2(place(w)) + '" y1="' + y +
            '" y2="' + (y + h) + '"/>');
        });
      }
      out.push(text("lab", X0, 16, vi ? "đèn chưa biết" : "the unknown lamp", "start"));
      strip(22, 54, lines);
      strip(104, 38, code[1]);
      // a joint for each line of the code: full when the lamp has it, dashed and open when it has not
      code[1].forEach(function (w) {
        var x = t.f2(place(w));
        out.push(fits(w, lines) ? '<line stroke="currentColor" stroke-width="1.6" x1="' + x + '" x2="' + x + '" y1="77" y2="103"/>' :
          '<circle fill="none" stroke="currentColor" stroke-width="1" cx="' + x + '" cy="96" r="3"/>');
      });
      out.push(text("lab", X0, 158, (vi ? "các vạch của " : "the lines of ") + (vi ? VI[v.code - 1] : code[0]), "start"));
      [400, 450, 500, 550, 600, 650, 700].forEach(function (w) {
        out.push('<line stroke="currentColor" stroke-width="0.8" x1="' + t.f2(place(w)) + '" x2="' + t.f2(place(w)) + '" y1="168" y2="173"/>');
        out.push(text("lab", t.f2(place(w)), 187, String(w)));
      });
      out.push('<line stroke="currentColor" stroke-width="0.8" x1="' + X0 + '" x2="' + X1 + '" y1="168" y2="168"/>');
      out.push(text("lab", 200, 205, vi ? "bước sóng, nm" : "wavelength, nm"));
      return out.join("");
    },
  };
})());
