/* P9, chapter 14: one electron from water to NADPH, and beside it the account of its energy. See figure.yaml. */
chbFigure("two-photons-one-electron", (function () {
  var W = 480, H = 340, INK = "#334155", STAR = "#B45309", DONE = "#15803D", GREY = "#6B7280", BLUE = "#1D4ED8";
  // the potential in volts, the place across, the photons so far, English, Vietnamese, the key
  var WAY = [
    [0.82, 0.06, 0, "water", "nước", "water"], [1.25, 0.22, 0, "the hole of photosystem II", "lỗ trống của hệ quang hoá II", "hole2"],
    [-0.57, 0.22, 1, "lifted in photosystem II", "được nâng lên ở hệ quang hoá II", "lift1"], [0.37, 0.5, 1, "plastocyanin", "plastocyanin", "copper"],
    [0.57, 0.64, 1, "the hole of photosystem I", "lỗ trống của hệ quang hoá I", "hole1"], [-1.2, 0.64, 2, "lifted in photosystem I", "được nâng lên ở hệ quang hoá I", "lift2"],
    [-0.42, 0.8, 2, "ferredoxin", "ferredoxin", "ferredoxin"], [-0.32, 0.95, 2, "NADPH", "NADPH", "nadph"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function step(v) { return Math.max(0, Math.min(WAY.length - 1, Math.round(v.n))); }
  function px(s) { return 52 + 285 * s; }
  function py(e) { return 72 + (e + 1.2) * 92; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = step(v), paid = 0, k;
      for (k = 1; k <= n; k++) if (WAY[k][2] > WAY[k - 1][2]) paid += WAY[k - 1][0] - WAY[k][0];
      return { photons: WAY[n][2], paid: paid, kept: WAY[0][0] - WAY[n][0], say: WAY[n][5] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = step(v), q = WAY[n], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(word(12, 22, vi ? "thế, tính bằng V" : "potential in V", "start"));
      out.push(word(12, 44, (vi ? "electron ở: " : "the electron: ") + q[vi ? 4 : 3], "start", BLUE, true));
      [-1, -0.5, 0, 0.5, 1].forEach(function (e) {
        out.push('<line x1="50" y1="' + t.f2(py(e)) + '" x2="342" y2="' + t.f2(py(e)) + '" style="stroke-width:1;stroke-opacity:.3;' + ink("stroke", GREY) + '"/>');
        out.push(word(44, py(e) + 5, (e < 0 ? "−" : e > 0 ? "+" : "") + t.num(Math.abs(e), e ? 1 : 0), "end"));
      });
      for (k = 0; k < WAY.length - 1; k++) {
        var a = WAY[k], b = WAY[k + 1], up = b[2] > a[2], done = k < n;
        out.push('<line x1="' + t.f2(px(a[1])) + '" y1="' + t.f2(py(a[0])) + '" x2="' + t.f2(px(b[1])) + '" y2="' + t.f2(py(b[0])) + '" stroke-linecap="round" style="stroke-width:' +
          (done ? 4.5 : 2) + ";stroke-opacity:" + (done ? 1 : 0.35) + ";" + ink("stroke", up ? STAR : GREY) + '"/>');
      }
      WAY.forEach(function (a) {
        out.push('<line x1="' + t.f2(px(a[1]) - 11) + '" y1="' + t.f2(py(a[0])) + '" x2="' + t.f2(px(a[1]) + 11) + '" y2="' + t.f2(py(a[0])) + '" style="stroke-width:3.5;' + ink("stroke", INK) + '"/>');
      });
      out.push('<circle cx="' + t.f2(px(q[1])) + '" cy="' + t.f2(py(q[0])) + '" r="8.5" style="stroke-width:2;stroke:var(--paper, #fff);' + ink("fill", BLUE) + '"/>');
      // the account: what the photons brought, and how high the electron stands above water
      var base = 272, unit = 58;
      [[388, m.paid, STAR, vi ? "đã trả" : "paid"], [444, m.kept, DONE, vi ? "còn giữ" : "kept"]].forEach(function (b) {
        var h = unit * b[1], top = Math.min(base, base - h);
        out.push('<rect x="' + (b[0] - 19) + '" y="' + t.f2(top) + '" width="38" height="' + t.f2(Math.abs(h)) + '" style="fill-opacity:.5;stroke-width:1.2;' + ink("fill", b[2]) + ";" + ink("stroke", b[2]) + '"/>');
        out.push(word(b[0], top - 7, (b[1] < -1e-9 ? "−" : "") + t.num(Math.abs(b[1]), 2), "middle", b[2], true));
        out.push(word(b[0], 330, b[3], "middle", b[2]));
      });
      out.push('<line x1="362" y1="' + base + '" x2="470" y2="' + base + '" style="stroke-width:1.5;' + ink("stroke", INK) + '"/>');
      out.push(word(472, 22, vi ? "eV cho một electron" : "eV for one electron", "end"));
      return out.join("");
    },
  };
})());
