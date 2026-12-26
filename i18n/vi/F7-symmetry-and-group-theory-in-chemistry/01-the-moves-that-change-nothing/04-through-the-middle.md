---
title: Xuyên qua tâm
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/04-through-the-middle.md
source_hash: f09255c3
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy lại viên gạch. Nó có tám đỉnh. Đặt ngón tay lên một đỉnh, đi thẳng qua tâm viên gạch, rồi đi tiếp ở phía bên kia đúng bằng quãng đường lúc đi vào. Bạn đang ở đâu? Lại ở một đỉnh, đỉnh đối diện. Đỉnh nào cũng thế, và mọi điểm khác của viên gạch cũng thế.

## Phép nghịch đảo {#sec:kal-inversion}

Phép đưa mọi điểm đi xuyên qua một điểm ở giữa, đến đúng khoảng cách ấy ở phía bên kia, là *phép nghịch đảo*. Kí hiệu của nó là $i$. Yếu tố của nó là điểm ấy, gọi là **tâm đối xứng**. Khi đặt tâm ở điểm không của các trục, phép này đổi cả ba dấu:
$$ (x, y, z) \;\to\; (-x, -y, -z). $$ {#eq:kal-inversion}

::: figure fig:kal-inversion-brick {fig=f7-01-inversion-of-a-brick width=1 interactive=inversion-of-a-brick}
Phép nghịch đảo của viên gạch. Mỗi đỉnh đi xuyên qua tâm đến đỉnh cùng cặp với nó. Tám đỉnh làm thành bốn cặp.
:::

Làm hai lần thì được $E$, vì đổi dấu hai lần là không đổi gì. Và cũng như phép gương, phép này không thể làm bằng tay. Nếu làm nó với chiếc găng phải, bạn được một chiếc găng trái.

Sulfur hexafluoride có tâm ở nguyên tử lưu huỳnh. Mỗi nguyên tử fluorine có một nguyên tử cùng cặp nằm đối diện, nên sáu nguyên tử làm thành ba cặp. Nguyên tử lưu huỳnh không có cặp. Nó cũng không cần, vì nó ở ngay tâm và đứng yên.

::: figure fig:kal-sf6 {fig=f7-01-sf6-through-the-middle width=1 interactive=sf6-through-the-middle}
Sulfur hexafluoride và tâm của nó. Sáu nguyên tử fluorine làm thành ba cặp, còn nguyên tử lưu huỳnh đứng yên.
:::

Từ đó có một cách thử nhanh. Trong một phân tử có tâm, mọi nguyên tử đi thành cặp cùng loại, trừ một nguyên tử có thể nằm ở tâm. Vậy nếu có hai nguyên tố *khác nhau* cùng có số nguyên tử lẻ thì phân tử không có tâm. Formaldehyde, $\ce{CH2O}$, có một carbon và một oxygen, và cả hai sẽ phải nằm ở tâm. Vậy không có tâm. Cách thử này chỉ biết nói "không". Methane, với một carbon và bốn hydrogen, qua được cách thử. Nhưng đối diện với mỗi nguyên tử hydrogen của nó chẳng có gì. Với cái hộp có bốn đỉnh đánh dấu, bạn thấy ngay: đỉnh đối diện với một đỉnh có dấu thì không có dấu.

## Nghịch đảo hay quay nửa vòng? {#sec:kal-inversion-or-turn}

Trên giấy, phép nghịch đảo có một phép sinh đôi. Hãy vẽ chữ N rồi quay nó 180°. Nó phủ kín chính nó. Bây giờ hãy đưa mỗi điểm đi xuyên qua tâm của chữ. Nó lại phủ kín chính nó, và điểm nào cũng rơi đúng vào chỗ của lần trước. Với một vật phẳng trong mặt phẳng của nó, không thể phân biệt hai phép này. Quay nửa vòng đổi dấu của $x$ và $y$, và chẳng có $z$ nào để nhìn vào.

Trong không gian thì có. Đây là hai phép đặt cạnh nhau.

| Phép | đưa $(x, y, z)$ đến | cái gì đứng yên |
| --- | --- | --- |
| quay nửa vòng quanh trục $z$ | $(-x, -y, z)$ | cả trục |
| nghịch đảo | $(-x, -y, -z)$ | một điểm |

Dấu thứ ba làm nên khác biệt. Khi quay nửa vòng, cái gì ở phía trước vẫn ở phía trước. Phép nghịch đảo đưa phía trước ra phía sau.

::: figure fig:kal-half-turn-or-inversion {fig=f7-01-half-turn-or-inversion width=1}
Cùng một hình vẽ, hai lần. Nét nêm đậm đi về phía bạn, nét nêm đứt đi ra xa bạn. Quay nửa vòng thì kiểu nét nêm giữ nguyên. Phép nghịch đảo đổi kiểu này thành kiểu kia.
:::

::: example ex:kal-half-turn-or-inversion (Hai nguyên tử trên một hình vẽ)
Một hình vẽ cho thấy một phân tử có nguyên tử chlorine ở (2; 1). Nét nêm nói rằng nguyên tử nằm phía trước tờ giấy, nên vị trí đầy đủ là (2; 1; 0,5). Có một nguyên tử chlorine nữa ở (−2; −1) trên giấy. Phép nào nối hai nguyên tử này?

*Nếu nét nêm thứ hai cũng đậm,* vị trí của nó là (−2; −1; 0,5). Phép quay nửa vòng quanh trục chĩa ra khỏi tờ giấy đưa (2; 1; 0,5) đến đó.

*Nếu nét nêm thứ hai là nét đứt,* vị trí của nó là (−2; −1; −0,5). Cả ba dấu đã đổi, vậy đó là phép nghịch đảo.

Trên giấy, các vị trí giống nhau trong cả hai trường hợp. Không có nét nêm thì không ai nói được.
:::

Khi gặp một cấu trúc trong sách và muốn biết nó có tâm không, hãy nhìn các nét nêm, đừng nhìn đường viền. Tốt hơn nữa là lắp mô hình.

::: figure fig:kal-has-centre {fig=f7-01-check-has-a-centre width=1}
Cho phần tự kiểm tra: methane, ethane, benzene và nước.
:::

::: check chk:through-the-middle
1. Trong bốn phân tử ở @fig:kal-has-centre, những phân tử nào có tâm? Với mỗi phân tử còn lại, hãy chỉ ra một nguyên tử không có cặp.
2. Một nguyên tử ở (1,2; −0,7; 0,3), và tâm nằm ở điểm không. Nguyên tử cùng cặp với nó ở đâu? Phép quay nửa vòng quanh trục $z$ sẽ đưa nó đến đâu?
3. $\ce{CHCl3}$ có thể có tâm không? Chỉ dùng công thức thôi.
4. Trong mặt phẳng, chữ S và chữ N có phép quay nửa vòng. Hãy hình dung chúng cắt từ bìa dày. Chữ dày ấy có tâm không?
:::

Ta đã dùng phép quay, phép gương và phép nghịch đảo, và lần nào cũng nhìn một cái là thấy trọn cả phép. Loại phép cuối cùng gồm hai bước, và đó là loại mà người ta hay bỏ sót.
