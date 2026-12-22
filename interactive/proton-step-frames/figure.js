/* F4, chapter 7: the step of a proton. The same places as in figs/F4/f4-07-proton-step-frames.py. Lengths in picometres. */
chbFigure("proton-step-frames", (function () {
  var W = 420, H = 170, K = 0.55, X0 = 138, Y0 = 88, OA = 97, OB = 96, MEET = 250, FAR = 340, LONE = 26;

  function places(t) {
    if (t <= 1) return [OA, FAR - (FAR - MEET) * t];
    if (t <= 2) return [OA + (MEET - OA - OB) * (t - 1), MEET];
    var d = MEET + (FAR - MEET) * (t - 2);
    return [d - OB, d];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = places(v.step), s = v.step;
      return { old: p[0], new: p[1] - p[0],
        say: s < 0.975 ? "near" : s < 1.025 ? "meet" : s < 1.975 ? "between" : s < 2.975 ? "part" : "end" };
    },
    draw: function (v, m, t) {
      var p = places(v.step), h = p[0], d = p[1], u = Math.min(1, Math.max(0, v.step - 1)), out = [];
      function X(x) { return t.f2(X0 + K * x); }
      function Y(y) { return t.f2(Y0 - K * y); }
      function bond(a, b, shift) {
        var size = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / size, uy = (b[1] - a[1]) / size;
        out.push('<line class="line" x1="' + X(a[0] + 20 * ux - shift * uy) + '" y1="' + Y(a[1] + 20 * uy + shift * ux) +
          '" x2="' + X(b[0] - 20 * ux - shift * uy) + '" y2="' + Y(b[1] - 20 * uy + shift * ux) + '"/>');
      }
      function atom(at, text, anchor) {
        out.push('<text class="lab" x="' + X(at[0]) + '" y="' + t.f2(Y0 - K * at[1] + 5) + '" style="font-size:15px" text-anchor="' +
          (anchor || "middle") + '">' + text + "</text>");
      }
      function pair(x, y, upright, name, r) {
        [1, -1].forEach(function (s) {
          out.push('<circle class="' + name + '" cx="' + X(x + (upright ? 0 : 6 * s)) + '" cy="' + Y(y + (upright ? 6 * s : 0)) +
            '" r="' + r + '"/>');
        });
      }
      var C = [-120, 0], O2 = [-180, 82], ME = [-180, -82], O = [0, 0], OH = [d, 0], HB = [d + 60, -70];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      bond(C, O, 0); bond(C, ME, 0); bond(C, O2, 5); bond(C, O2, -5); bond(OH, HB, 0);
      atom(C, "C"); atom(O2, "O"); atom(O, "O"); atom([h, 0], "H"); atom(OH, "O"); atom(HB, "H");
      atom([-170, -82], "CH₃", "end");
      pair(0, 26, false, "fill-ink", 1.7); pair(0, -26, false, "fill-ink", 1.7);
      pair(d, 26, false, "fill-ink", 1.7); pair(d + 26, 5, true, "fill-ink", 1.7);
      pair(-180, 108, false, "fill-ink", 1.7); pair(-207, 82, true, "fill-ink", 1.7);
      pair(OA / 2 + u * (LONE - OA / 2), 0, true, "fill-a", 2.7);
      pair(d - LONE + u * (LONE - OB / 2), 0, true, "fill-a", 2.7);
      if (v.step < 1.4) atom([d + 24, 40], "−");
      if (v.step > 1.6) atom([24, 40], "−");
      return out.join("");
    },
  };
})());
