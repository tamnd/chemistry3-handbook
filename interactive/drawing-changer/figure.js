/* O2, chapter 13: β-glucose from one drawing to the next. P has for each drawing the places of the same twelve atoms, with a bond of the ring near 1, as
   stages() of figs/O2/_o2_13.py gives them. The still twin is figs/O2/o2-13-drawing-changer.py. */
chbFigure("drawing-changer", (function () {
  var W = 420, H = 270, S = 50, CX = 210, CY = 120, GREEN = "#0F6868", RED = "#C30503";
  // carbon 1 to 6, then the O of the ring and the O of carbon 1 to 4
  var P = [
    [[0.0, 1.8], [0.0, 1.08], [0.0, 0.36], [0.0, -0.36], [0.0, -1.08], [0.0, -1.8], [0.68, -1.08], [0.5, 2.22], [0.68, 1.08], [-0.68, 0.36], [0.68, -0.36]],
    [[1.15, 0.0], [0.575, -0.644], [-0.575, -0.644], [-1.15, 0.0], [-0.575, 0.644], [-0.575, 1.357], [0.575, 0.644], [1.15, 0.713], [0.575, -1.357], [-0.575, -0.219], [-1.15,
        -0.713]],
    [[0.975, -0.32], [0.18, -0.283], [-0.794, -0.457], [-0.975, 0.32], [-0.18, 0.283], [-0.369, 1.099], [0.794, 0.457], [1.754, -0.181], [0.324, -0.905], [-1.43, -0.427],
        [-1.754, 0.181]],
    [[0.909, -0.525], [0.0, -1.05], [-0.909, -0.525], [-0.909, 0.525], [0.0, 1.05], [0.0, 1.942], [0.909, 0.525], [1.682, -0.971], [0.0, -1.942], [-1.682, -0.971], [-1.682,
        0.971]]];
  // from carbon 1 to 5 to their numbers, in the same four drawings
  var NEAR = [[[0.3, -0.06], [-0.27, 0.0], [0.27, 0.0], [-0.27, 0.0], [-0.27, 0.0]],
    [[0.25, -0.16], [-0.05, 0.25], [0.0, -0.27], [-0.22, 0.14], [-0.26, 0.07]],
    [[0.08, -0.28], [0.16, 0.18], [0.2, 0.19], [0.2, -0.16], [0.0, -0.25]],
    [[0.0, -0.32], [0.0, 0.336], [0.291, 0.168], [0.291, -0.168], [0.0, -0.336]]];
  // ladder to flat ring: for each bond the atoms, then length and angle in the one and in the other
  var CURL = [[0, 1, 0.72, -90.0, 0.863, -131.76], [1, 2, 0.72, -90.0, 1.15, -180.0], [2, 3, 0.72, -90.0, 0.863, -228.24], [3, 4, 0.72, -90.0, 0.863, -311.76], [4, 5, 0.72, -90.0, 0.713,
        -270.0], [4, 6, 0.68, 0.0, 1.15, 0.0], [0, 7, 0.653, 40.03, 0.713, 90.0], [1, 8, 0.68, 0.0, 0.713, -90.0], [2, 9, 0.68, -180.0, 0.425, -270.0], [3, 10, 0.68, 0.0,
        0.713, -90.0]];
  var CHAIN = [[0, 1], [1, 2], [2, 3], [3, 4]], ARMS = [[4, 6], [0, 7], [1, 8], [2, 9], [3, 10], [4, 5]];
  var UP = [0, 1, 0, 1, 0, 1];      // the arms of the skeleton that are full wedges: O of carbon 1, O of carbon 3 and carbon 6

  function mix(a, b, w) { return a.map(function (q, i) { return [q[0] + w * (b[i][0] - q[0]), q[1] + w * (b[i][1] - q[1])]; }); }
  function middle(q) { return [0, 1].map(function (x) { return (q[0][x] + q[1][x] + q[2][x] + q[3][x] + q[4][x]) / 5; }); }
  function places(s) {
    var k = Math.min(Math.floor(s), 2), w = s - k;
    if (k) return mix(P[k], P[k + 1], w);
    var at = [[0, 0]];
    var u = Math.min(w / 0.65, 1), r = Math.max((w - 0.65) / 0.35, 0);
    CURL.forEach(function (b) {                    // the chain curls to a C, and then carbon 5 turns: its OH comes up and carbon 6 goes out of the way
      var way = b[1] === 6 ? -45 : b[1] === 5 ? -330 : b[5], f = b[1] === 6 ? r : u;
      var far = (1 - f) * b[2] + f * b[4], a = ((1 - u) * b[3] + u * way + r * (b[5] - way)) * Math.PI / 180;
      at[b[1]] = [at[b[0]][0] + far * Math.cos(a), at[b[0]][1] + far * Math.sin(a)];
    });
    var m = mix([middle(P[0])], [middle(P[1])], w)[0], n = middle(at);
    return at.map(function (q) { return [q[0] + m[0] - n[0], q[1] + m[1] - n[1]]; });
  }
  function whole(s, n) { return Math.abs(s - n) < 0.01; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.step;
      return { oxygens: s < 0.99 ? 1 : 2, say: whole(s, 0) ? "ladder" : whole(s, 1) ? "flat" : whole(s, 2) ? "chair" : whole(s, 3) ? "skeleton" :
        s < 1 ? "closing" : s < 2 ? "bending" : "spreading" };
    },
    draw: function (v, m, t) {
      var open = v.step < 0.99, at = places(v.step).map(function (q) { return [CX + S * q[0], CY - S * q[1]]; });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function line(a, b, cut, more) {
        var dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, f = 1 - Math.min(cut / d, 0.8);
        out.push('<line class="stick" x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(a[0] + f * dx) + '" y2="' + t.f2(a[1] + f * dy) + '" ' + (more || "") + "/>");
      }
      function wedge(a, b, full) {
        var dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy), u = [dx / d, dy / d], L = d - 10, k;
        function side(r, w) { return t.f2(a[0] + r * u[0] - w * u[1]) + " " + t.f2(a[1] + r * u[1] + w * u[0]); }
        if (full) out.push('<path d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "L" + side(L, 4) + "L" + side(L, -4) + 'Z" style="fill:var(--ink, #1a1a1a)"/>');
        else for (k = 1; k <= 7; k++) out.push('<path class="line" d="M' + side(L * k / 7, 4 * k / 7) + "L" + side(L * k / 7, -4 * k / 7) + '"/>');
      }
      function letter(q, words, left, colour) {
        out.push('<text class="lab" x="' + t.f2(q[0] + (left ? 5 : -5)) + '" y="' + t.f2(q[1] + 5) + '" text-anchor="' + (left ? "end" : "start") + '" style="font-size:14px' +
          (colour ? ";fill:color-mix(in srgb, " + colour + ' 85%, var(--ink, #1a1a1a))"' : '"') + ">" + words + "</text>");
      }
      if (v.numbers) out.push('<circle cx="' + t.f2(at[0][0]) + '" cy="' + t.f2(at[0][1]) + '" r="10" style="fill:' + GREEN + ';fill-opacity:0.28"/>');
      CHAIN.forEach(function (b) { line(at[b[0]], at[b[1]], 0); });
      if (!open) line(at[0], at[6], 9);
      else if (v.step > 0.6) line(at[0], at[6], 9, 'stroke-dasharray="1 5" style="stroke:' + GREEN + '"');
      ARMS.forEach(function (b, k) {
        var p = at[b[0]], q = at[b[1]], left = q[0] < p[0] - 9;
        if (k === 1 && open) {
          var d = Math.hypot(q[0] - p[0], q[1] - p[1]), n = [-(q[1] - p[1]) / d * 2.4, (q[0] - p[0]) / d * 2.4];
          [-1, 1].forEach(function (s) { line([p[0] + s * n[0], p[1] + s * n[1]], [q[0] + s * n[0], q[1] + s * n[1]], 9); });
        } else if (whole(v.step, 3) && k > 0) wedge(p, q, UP[k]);
        else line(p, q, 9);
        if (k === 5) letter(q, left ? "HOH₂C" : "CH₂OH", left);
        else if (k === 0 && !open || k === 1 && open) letter(q, "O", false, RED);
        else letter(q, left ? "HO" : "OH", left, RED);
      });
      if (v.numbers) {
        var k0 = Math.min(Math.floor(v.step), 2), w0 = v.step - k0, near = mix(NEAR[k0], NEAR[k0 + 1], k0 ? w0 : Math.min(w0 / 0.65, 1)).concat([v.step < 0.1 ? [-0.32, 0] : [0, 0.3]]);
        near.forEach(function (d, k) {
          out.push('<text class="lab" x="' + t.f2(at[k][0] + S * d[0]) + '" y="' + t.f2(at[k][1] - S * d[1] + 4) + '" text-anchor="middle" style="font-size:12px;font-weight:' + (k ? 400 : 700) +
            '">' + (k + 1) + "</text>");
        });
      }
      var vi = t.lang === "vi", names = vi ? ["thang", "vòng phẳng", "ghế", "khung"] : ["ladder", "flat ring", "chair", "skeleton"];
      names.forEach(function (w, k) {
        var x = 60 + 100 * k;
        out.push('<circle cx="' + x + '" cy="246" r="3" class="fill-ink"/>');
        out.push('<text class="lab" x="' + x + '" y="265" text-anchor="middle" style="font-size:12px">' + w + "</text>");
      });
      out.push('<line class="axis" x1="60" y1="246" x2="360" y2="246"/><circle cx="' + t.f2(60 + 100 * v.step) + '" cy="246" r="6" class="fill-a"/>');
      return out.join("");
    },
  };
})());
