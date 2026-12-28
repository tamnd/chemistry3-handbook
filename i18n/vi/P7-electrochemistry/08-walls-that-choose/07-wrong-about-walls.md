---
title: Những ý nghĩ sai về bức tường
source: content/P7-electrochemistry/08-walls-that-choose/07-wrong-about-walls.md
source_hash: cdca45b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 2023, ba giáo viên sinh lí học công bố một bài kiểm tra 17 câu mà 534 sinh viên ở bảy trường đã làm [@doherty2023]. Các sinh viên nói *điều gì* xảy ra trong dây thần kinh tốt hơn là nói nó xảy ra *thế nào*. Với họ, gộp chênh lệch nồng độ và lực điện lại với nhau là việc khó. Những câu trả lời sai mà hấp dẫn thì dùng các chữ như gradient và cân bằng, hoặc gán ý muốn cho ion. Chúng tôi chỉ đọc phần tóm tắt của bài báo này. Bốn ý dưới đây là do chúng tôi tự chọn, và chúng tôi không biết mỗi ý phổ biến đến đâu.

## Tế bào đầy lên {#sec:wal-fills-up}

::: misconception mis:wal-cell-fills-up (Sau một tín hiệu, tế bào đầy ion sodium)
*"Ion sodium ùa vào, nên sau một tín hiệu, bên trong có nhiều ion sodium như bên ngoài. Rồi cái bơm phải dọn dẹp trước tín hiệu kế tiếp."* Với một tín hiệu, lượng ion sodium trong một sợi khổng lồ thay đổi khoảng một phần 660 000 (@sec:wal-one-signal). Điện áp thì lật ngược, còn các nồng độ ở yên.
:::

::: figure fig:wal-wrong-cell-fills-up {fig=p7-08-wrong-cell-fills-up width=1}
Bên trái, sai: bên trong sau một tín hiệu, đầy ion sodium. Bên phải: bên trong đúng như nó là, chỗ nào cũng có ion potassium, và chỉ thêm vài ion sodium, tất cả nằm sát tường. Số hạt là do chúng tôi tự nghĩ ra.
:::

Lỗi là ở chữ "ùa". Nó đúng về tốc độ và sai về lượng. Hãy hỏi "bao nhiêu?" rồi đếm như trong @ex:wal-count.

## Cái bơm làm ra điện áp {#sec:wal-pump-voltage}

::: misconception mis:wal-pump-makes-voltage (Cái bơm trực tiếp làm ra điện áp khi nghỉ)
*"Cái bơm đưa ba điện tích dương ra và hai vào, nên nó làm bên trong âm."* Có, nhưng phần này chỉ vài milivôn (@sec:wal-not-equilibrium). Điện áp đến từ chỗ rò của ion potassium. Cái bơm giữ các nồng độ, và không có chúng thì cũng không có rò.
:::

Một phép thử: hãy tắt cái bơm trong đầu bạn. Nếu chính cái bơm làm ra điện áp thì điện áp sẽ mất trong vài phần nghìn giây. Nếu nó chỉ làm đầy lại kho, điện áp tắt dần qua nhiều giờ. @exr:wal-which-part-is-slow có các con số.

## Tế bào rỗng {#sec:wal-empty-cell}

::: misconception mis:wal-no-plus-inside (Ion sodium đi vào vì tế bào không có điện tích dương)
*"Bên trong âm, nên nó thiếu ion dương, và ion sodium muốn lấp chỗ trống."* Bên trong có bao nhiêu điện tích âm thì có bấy nhiêu điện tích dương, chỉ lệch một trong vài chục nghìn (@sec:wal-size). Hai điều kéo ion sodium vào, và không điều nào là một ý muốn. Bên ngoài có nhiều ion sodium hơn, nên từ đó có nhiều ion gặp cửa hơn. Và điện trường trong tường đẩy một điện tích dương vào trong.
:::

Ở đỉnh tín hiệu, bên trong dương, và ion sodium vẫn đi vào, dù bây giờ điện trường đẩy nó ra. Ion potassium chỉ dừng lại ở −90 mV. Một câu về "chỗ trống" không giải thích được điều này. Hai lực đẩy kia thì được.

## Khối gel không có tường {#sec:wal-needs-no-wall}

::: misconception mis:wal-needs-a-wall (Không có màng thì không có thế màng)
*"Gel không có da, nên không thể có điện áp giữa gel và nước."* Cái cần có là một ion không qua được, chứ không phải một bức tường. Trong gel, các sợi giữ ion ấy lại (@def:wal-donnan-equilibrium). Bậc điện thế nằm ở mép, nơi các điện tích cố định kết thúc (@sec:wal-equal-products).
:::

## Hai cái bẫy nhỏ hơn

- *"Âm 70 mV thì nhỏ hơn âm 60."* Hãy nói "âm hơn" hoặc "xa số không hơn". Với một điện áp có dấu, "lớn hơn" và "nhỏ hơn" dễ gây lẫn.
- *"Thuỷ tinh đo xem nước có tính acid đến đâu."* Nó đo một điện áp đi theo hoạt độ của $\ce{H+}$. Trong một base mạnh, đó có thể là hoạt độ của ion sodium.

::: check chk:wrong-about-walls
1. Hình vẽ trong một cuốn sách cho thấy một tế bào với mười dấu cộng ở ngoài và mười dấu trừ ở trong, ngoài ra không có gì. Hình ấy tốt ở điểm nào, và người đọc có thể học sai điều gì?
2. Hãy sửa câu này: "Ion potassium muốn rời tế bào, nhưng bên trong âm không cho nó đi."
3. Một tế bào có cái bơm đưa một $\ce{Na+}$ ra để đổi lấy một $\ce{K+}$ vào. Khi nghỉ, nó còn điện áp không?
:::
