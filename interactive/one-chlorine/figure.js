/* E2, chapter 4: one chlorine atom goes round and round between six ozone molecules and six oxygen atoms; see figure.yaml.
   Each odd step is Cl + O3 -> ClO + O2 and each even step ClO + O -> Cl + O2. */
chbFigure("one-chlorine", (function () {
  var W = 460, H = 300, N = 6, CX = 230, CY = 158, R = 62, OX = "#C30503", CL = "#5DB77D", GREEN = "#15803D", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function balls(list, x, y, r, f2) {                                                      // list: [[colour, dx, dy]] in radii
    return list.map(function (b) { return '<circle class="atom" fill="' + b[0] + '" cx="' + f2(x + b[1] * r) + '" cy="' + f2(y + b[2] * r) + '" r="' + f2(r) + '"/>'; }).join("");
  }
  function name(x) { return '<text class="symbol" x="' + x + '" y="' + (CY + 5) + '" font-size="13" fill="#1F2328" text-anchor="middle">Cl</text>'; }
  var O3 = [[OX, -1.35, 0.45], [OX, 1.35, 0.45], [OX, 0, -0.45]], O2 = [[OX, -0.8, 0], [OX, 0.8, 0]], O1 = [[OX, 0, 0]];
  function arc(from, to, on, f2) {                                                         // clockwise on the page, angles in degrees
    var a = from * Math.PI / 180, b = to * Math.PI / 180, p = [CX + R * Math.cos(a), CY + R * Math.sin(a)], q = [CX + R * Math.cos(b), CY + R * Math.sin(b)];
    var hex = on ? GREEN : GREY, u = [-Math.sin(b), Math.cos(b)], n = [Math.cos(b), Math.sin(b)], tip = [q[0] + 9 * u[0], q[1] + 9 * u[1]];
    return '<g opacity="' + (on ? 1 : 0.35) + '"><path fill="none" stroke-width="' + (on ? 4 : 2) + '" ' + ink("stroke", hex) + ' d="M' + f2(p[0]) + " " + f2(p[1]) + "A" + R + " " + R + " 0 0 1 " + f2(q[0]) + " " + f2(q[1]) + '"/>' +
      '<path ' + ink("fill", hex) + ' d="M' + f2(tip[0]) + " " + f2(tip[1]) + "L" + f2(q[0] + 6 * n[0]) + " " + f2(q[1] + 6 * n[1]) + "L" + f2(q[0] - 6 * n[0]) + " " + f2(q[1] - 6 * n[1]) + 'Z"/></g>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gone = Math.ceil(v.step / 2), rounds = Math.floor(v.step / 2);
      return { gone: gone, rounds: rounds, made: v.step, say: v.step === 0 ? "start" : v.step === 2 * N ? "end" : v.step % 2 ? "oxide" : "free" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, odd = v.step % 2 === 1, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, on;
      for (k = 0; k < N; k++) {                                                            // what waits, at the left
        on = k < N - m.gone;
        out += '<g opacity="' + (on ? 1 : 0.13) + '">' + balls(O3, 40 + 50 * (k % 2), 60 + 34 * Math.floor(k / 2), 8, f2) + "</g>";
        on = k < N - m.rounds;
        out += '<g opacity="' + (on ? 1 : 0.13) + '">' + balls(O1, 34 + 30 * (k % 3), 206 + 28 * Math.floor(k / 3), 8, f2) + "</g>";
      }
      for (k = 0; k < 2 * N; k++) if (k < m.made) out += balls(O2, 362 + 34 * (k % 3), 60 + 34 * Math.floor(k / 3), 8, f2);
      out += text(65, 28, vi ? "ozone, còn " + (N - m.gone) : "ozone, " + (N - m.gone) + " left") + text(65, 184, vi ? "nguyên tử O, còn " + (N - m.rounds) : "O atoms, " + (N - m.rounds) + " left");
      out += text(396, 28, vi ? "oxygen, đã có " + m.made : "oxygen, " + m.made + " made");
      out += arc(205, 328, odd, f2) + arc(25, 148, !odd && v.step > 0, f2);
      out += '<g opacity="' + (odd ? 0.2 : 1) + '">' + balls([[CL, 0, 0]], CX - R, CY, 15, f2) + "</g>" + '<g opacity="' + (odd ? 1 : 0.2) + '">' + balls([[OX, 1.35, 0], [CL, 0, 0]], CX + R, CY, 15, f2) + "</g>";
      out += name(CX - R) + name(CX + R);
      out += text(CX, 62, odd ? "Cl + O₃ → ClO + O₂" : "") + text(CX, 262, !odd && v.step > 0 ? "ClO + O → Cl + O₂" : "");
      return out + text(CX, CY - 4, vi ? "vòng" : "rounds") + text(CX, CY + 14, String(m.rounds));
    },
  };
})());
