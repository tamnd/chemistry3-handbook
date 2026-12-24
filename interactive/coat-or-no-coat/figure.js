/* O2, chapter 2: a plan with a coat, on paper. The left group is a ketone, an OH group or a ketone in its coat (a ring acetal), and the right
   group is an ester or a CH2OH group. The small molecule above is the start, and the large one is the end. Left out on purpose: amounts,
   times, temperatures and the names of reagents. */
chbFigure("coat-or-no-coat", (function () {
  var W = 480, H = 270, RED = "#B91C1C", TEAL = "#0F6B66", MAGENTA = "#86198F";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function end(v) {
    var left = v.coat ? (v.open ? "ketone" : "coat") : "alcohol";       // each hydride changes a ketone without a coat
    return { left: left, right: v.strong ? "alcohol" : "ester" };
  }
  function molecule(out, t, x, y, b, left, right, news) {
    function line(p, q, hex) {
      out.push('<line x1="' + t.f2(x + b * p[0]) + '" y1="' + t.f2(y - b * p[1]) + '" x2="' + t.f2(x + b * q[0]) + '" y2="' + t.f2(y - b * q[1]) + '" ' + (hex ? ink("stroke", hex, "stroke-width:2") : 'class="line" style="stroke-width:' + (b > 25 ? 2 : 1.4) + '"') + "/>");
    }
    function word(p, words, side, hex) {
      out.push('<text class="lab" text-anchor="' + side + '" x="' + t.f2(x + b * p[0]) + '" y="' + t.f2(y - b * p[1] + (b > 25 ? 5.5 : 4)) + '" ' + ink("fill", hex || RED, "font-size:" + (b > 25 ? 16 : 12) + "px") + ">" + words + "</text>");
    }
    var c = 0.866, ring = [[-1, 0], [-0.5, c], [0.5, c], [1, 0], [0.5, -c], [-0.5, -c]], i, a = news ? MAGENTA : RED;
    for (i = 0; i < 6; i++) line(ring[i], ring[(i + 1) % 6]);
    if (left === "ketone") { line([-1, 0.07], [-1.74, 0.07]); line([-1, -0.07], [-1.74, -0.07]); word([-1.98, 0], "O", "middle"); }
    if (left === "alcohol") { line([-1, 0], [-1.7, 0]); word([-1.8, 0], "HO", "end", a); }
    if (left === "coat") {
      line([-1, 0], [-1.42, 0.57], TEAL); line([-1, 0], [-1.42, -0.57], TEAL);
      word([-1.6, 0.8], "O", "middle", TEAL); word([-1.6, -0.8], "O", "middle", TEAL);
      line([-1.85, 0.75], [-2.5, 0.5], TEAL); line([-2.5, 0.5], [-2.5, -0.5], TEAL); line([-2.5, -0.5], [-1.85, -0.75], TEAL);
    }
    line([1, 0], [2, 0]);
    if (right === "ester") {
      line([1.94, 0.04], [2.3, 0.66]); line([2.06, -0.04], [2.42, 0.58]); word([2.52, 0.87], "O", "middle");
      line([2, 0], [2.4, -0.68]); word([2.52, -0.87], "O", "middle"); line([2.77, -0.87], [3.45, -0.87]);
    } else { line([2, 0], [2.4, -0.68]); word([2.36, -0.92], "OH", "start", a); }
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = end(v);
      return { ketones: e.left === "ketone" ? 1 : 0, esters: e.right === "ester" ? 1 : 0, ohs: (e.left === "alcohol" ? 1 : 0) + (e.right === "alcohol" ? 1 : 0),
        say: !v.coat ? (v.strong ? "both" : "ketone") : !v.strong ? "still" : v.open ? "aim" : "worn" };
    },
    draw: function (v, m, t) {
      var e = end(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      molecule(out, t, 105, 48, 22, "ketone", "ester", false);
      out.push('<path d="M196 48 H 240 V 78" class="line"/>', '<path d="M240 86 L235 76 L245 76 Z" class="fill-ink"/>');
      molecule(out, t, W / 2 - 18, 180, 50, e.left, e.right, true);
      return out.join("");
    }
  };
})());
