---
title: Tình cờ đến trước
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/05-chance-comes-first.md
source_hash: 8102735a
translator: agent:vi-2026-12
reviewed_by: ""
---

Khâu sửa chữa thì tốt chứ không hoàn hảo. Có những tổn thương gặp cỗ máy sao chép trước, và có những chữ bị chép sai mà chẳng cần tổn thương nào. Vì vậy thỉnh thoảng văn bản của một tế bào lại thay đổi. Bây giờ đến câu hỏi cũ. *Một tế bào thay đổi vì nó phải thay đổi, hay nó đã thay đổi từ trước?*

## Hai câu chuyện {#sec:dmg-two-stories}

Vào những năm 1940, người ta thấy điều này. Một cốc đầy vi khuẩn gặp một loại phage, một virus chỉ tấn công vi khuẩn. Cái cốc đang đục vì tế bào thì trở nên trong. Nhưng có vài tế bào sống tiếp, và phage cũng chẳng làm gì được con cháu của chúng. Trong các tế bào ấy có một điều gì đó đã khác đi mãi mãi.

Có hai câu chuyện giải thích việc này. Ở câu chuyện thứ nhất, chính phage là nguyên nhân. Mỗi tế bào gặp nó có một xác suất nhỏ để thay đổi, như một lời đáp. Ở câu chuyện thứ hai, thay đổi đã đến sớm hơn, trong một lần chép nào đó, khi chưa hề có phage. Phép thử không làm ra những tế bào này. Nó để lộ chúng ra.

Làm sao bạn phân biệt hai câu chuyện? Bạn không thể nhìn sớm hơn, vì nhìn *chính là* phép thử. Cả hai câu chuyện đều nói rằng có vài tế bào sống. Dường như không cách đếm nào quyết định được. Năm 1943, Salvador Luria và Max Delbrück tìm ra một cách. Cách ấy không dùng số tế bào sống, mà dùng việc con số ấy *phân tán* nhiều hay ít [@luria1943; @greenspan2024].

## Đi theo cây gia đình {#sec:dmg-family-tree}

Đừng bắt đầu với một cái cốc. Hãy bắt đầu với nhiều mẻ nhỏ, mỗi mẻ có vài tế bào, và để mỗi mẻ tự lớn lên. Rồi thử tất cả.

::: figure fig:dmg-before-or-after {fig=b3-05-before-or-after width=1}
Hai cây gia đình của tế bào. Phía trên, một thay đổi đến sớm, và mọi tế bào con cháu đều có nó. Phía dưới, các tế bào chỉ thay đổi ở hàng cuối cùng, khi phép thử đến.
:::

*Câu chuyện một: lúc thử.* Các thay đổi chỉ đến ở hàng cuối cùng, tế bào nào thay đổi cho riêng tế bào ấy. Mẻ nào cũng có nhiều tế bào và một xác suất nhỏ, vì vậy các mẻ có số tế bào thay đổi gần bằng nhau: chỗ này hơn vài cái, chỗ kia kém vài cái.

*Câu chuyện hai: trước khi thử.* Bây giờ thời điểm trở nên quan trọng. Nếu một tế bào thay đổi ở lượt nhân đôi đầu tiên thì nửa mẻ là con cháu của nó. Nếu nó thay đổi ở lượt cuối cùng thì chỉ có một tế bào. Những thay đổi sớm thì hiếm, vì khi ấy còn ít tế bào. Vì vậy phần lớn các mẻ có rất ít hoặc không có tế bào nào, và thỉnh thoảng có một mẻ có cả một đám đông.

::: derivation der:dmg-early-weighs (Vì sao các thay đổi sớm làm phân tán) {lean="none: một tổng theo các lượt, với phép gần đúng cho xác suất nhỏ"}
Hãy bắt đầu với một tế bào và để nó nhân đôi $n$ lần. Ở lượt $g$ có $2^g$ tế bào mới. Cho mỗi tế bào ấy thay đổi với xác suất nhỏ $p$.

*Trung bình.* Ở lượt $g$, ta chờ đợi $p\,2^g$ thay đổi. Mỗi thay đổi để lại $2^{n-g}$ tế bào ở hàng cuối. Tích là $p\,2^n$, và $g$ đã biến mất. Vậy lượt nào cũng góp một phần bằng nhau, và cả $n$ lượt cùng nhau cho
$$ \text{trung bình} = n\,p\,2^n . $$

*Độ phân tán.* Với những sự kiện hiếm không biết gì về nhau, phương sai của số sự kiện bằng trung bình, ở đây là $p\,2^g$ (@sec:ctl-poisson). Nếu mỗi sự kiện được tính $2^{n-g}$ lần thì phương sai tăng theo bình phương của số ấy:
$$ \text{phương sai} = \sum_{g=1}^{n} p\,2^g \times 2^{2(n-g)} = p\,2^{n} \sum_{g=1}^{n} 2^{n-g} = p\,2^n\,(2^n - 1) . $$

*So sánh.* Tỉ số là
$$ \frac{\text{phương sai}}{\text{trung bình}} = \frac{2^n - 1}{n} . $$ {#eq:dmg-early-scatter}
Khi các thay đổi chỉ đến ở hàng cuối, phương sai bằng trung bình, và tỉ số là 1. Với $n = 6$ nó là 10,5, và với $n = 10$ nó là 102.
:::

::: example ex:dmg-two-scatters (Hai bộ mẻ tế bào)
Một chương trình đã cho 20 mẻ lớn lên từ một tế bào đến 64 tế bào, hai lần. Cả hai lần, xác suất được chọn sao cho trung bình chờ đợi là 4. Đây là số tế bào đã thay đổi.

*Bộ thứ nhất:* 6, 4, 1, 0, 2, 2, 0, 3, 3, 16, 4, 26, 3, 0, 0, 1, 8, 0, 21, 8.

*Bộ thứ hai:* 5, 6, 4, 5, 2, 7, 1, 5, 5, 3, 4, 7, 3, 2, 7, 2, 5, 5, 9, 5.

Các trung bình là 5,4 và 4,6. Điều đó không nói được nhiều. Các phương sai là 51 và 3,9. Ở bộ thứ nhất, phương sai gấp chín lần trung bình, còn ở bộ thứ hai nó lớn cỡ trung bình. Vậy bộ thứ nhất đã thay đổi *trước* phép thử, và bộ thứ hai thay đổi *lúc* thử. Các mẻ trống cũng nói như vậy: năm trong 20 mẻ so với không mẻ nào.
:::

::: figure fig:dmg-two-scatters {fig=b3-05-two-scatters width=1 interactive=two-scatters}
Hai bộ của ví dụ. Mỗi cột là một mẻ. Các con số do một chương trình đưa ra và được đặt ra cho trang này.
:::

## Điều người ta thấy năm 1943 {#sec:dmg-found-in-1943}

::: experiment xp:dmg-cultures (Nhiều mẻ nhỏ so với một mẻ lớn)
Trước hết là phần đối chứng. Mười mẫu được lấy từ *một* mẻ lớn rồi đếm. Chúng chỉ được phép phân tán do tình cờ. Trong ba thí nghiệm như thế, các phương sai là 15, 27 và 3,8.

Rồi đến các mẻ nhỏ, mỗi mẻ tự lớn lên. Phương sai của chúng nằm giữa 40,8 và 3498. Thường gặp nhất là một mẻ không có tế bào sống sót nào, và có vài mẻ có đến hàng trăm [@greenspan2024].
:::

Đó là độ phân tán của câu chuyện thứ hai. Những tế bào sống sót đã chẳng học được gì từ phage. Chúng đã có ở đó trước khi nó đến. Thay đổi ấy là một đột biến, và nó rơi vào một tế bào một cách tình cờ, như một chữ tình cờ rụng khỏi đường của nó.

::: law law:dmg-chance-before-need (Tình cờ có trước nhu cầu) {evidence=xp:dmg-cultures lean="none: một phát biểu về một thí nghiệm với tế bào sống"}
Trong các mẻ của năm 1943, các thay đổi đến trước phép thử và không để ý gì đến nó. Phép thử không gây ra chúng. Nó cho thấy những tế bào nào vốn đã có chúng.
:::

Định luật này không nói gì? Nó không nói rằng mọi chữ thay đổi thường như nhau. Một C có nhóm methyl thay đổi thường hơn các chữ khác, và trong bóng tối thì không T nào nối với láng giềng của nó. Nó cũng không nói rằng *số* thay đổi là như nhau trong mọi điều kiện. Những thí nghiệm về sau với các tế bào bị đói đã mở ra một cuộc tranh luận về điều này, và cuộc tranh luận ấy chưa kết thúc bằng một câu nào [@wikipedialuriadelbruck2026]. "Tình cờ" chỉ có một nghĩa: *một thay đổi có ích hay không thì chẳng can dự gì vào việc nó có đến hay không.*

Hãy ráp các mảnh lại. Nước, oxygen và ánh sáng làm việc ở những chỗ không hề biết gì về ý nghĩa. Khâu sửa chữa làm việc với các hình dạng. Cỗ máy sao chép làm việc với các cặp. Không ở đâu trong chương này có một phân tử biết văn bản dùng để làm gì. Vậy một nhu cầu len vào bằng cách nào được?
