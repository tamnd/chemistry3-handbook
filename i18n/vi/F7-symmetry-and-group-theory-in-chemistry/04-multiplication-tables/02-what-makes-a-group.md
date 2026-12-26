---
title: Thế nào là một nhóm
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/02-what-makes-a-group.md
source_hash: ffe4e5cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người đưa cho bạn một danh sách phép và nói: "Đây là các phép của một phân tử, đủ cả." Bạn không thấy phân tử. Bạn có thể phát hiện ra danh sách ấy sai không?

Giả sử danh sách là $E$, $\sigma_1$, $\sigma_2$. Bạn làm $\sigma_1$, và phân tử phủ kín chính nó. Bạn làm $\sigma_2$, và nó lại phủ kín chính nó. Nhưng cả hai gộp lại là phép quay một phần ba vòng (@prop:kal-two-mirrors). Vậy phân tử phủ kín chính nó sau một phép quay không có trong danh sách. Danh sách có một lỗ hổng. Không phân tử nào có đúng ba phép này.

## Bốn điều luôn đúng {#sec:mtb-four-rules}

Danh sách *đủ mọi* phép của một vật thì không có lỗ hổng. Có bốn câu đúng với nó, và câu nào cũng suy ra từ chỗ phép là cái gì.

*Nó khép kín.* Nếu vật phủ kín chính nó sau $R$ và lại phủ kín chính nó sau $Q$, thì nó phủ kín chính nó sau cả hai. Vậy $QR$ có trong danh sách.

*Nó có một phép không làm gì.* $E$ có trong mọi danh sách, như bạn đã biết từ cái bút chì và cái cốc.

*Mỗi phép có một đường về.* Nếu một phép đưa vật về trùng với chính nó, thì cũng chuyển động ấy, chạy ngược lại, cũng làm được như vậy. Đường về của $R$ được viết là $R^{-1}$, và $R^{-1}R = E$. Với phép quay một phần ba vòng, đó là phép quay hai phần ba vòng. Với một phép gương, đó là chính phép gương ấy làm thêm lần nữa.

*Dấu ngoặc không quan trọng.* Lấy ba phép: trước là $R$, rồi $Q$, rồi $P$. Bạn có thể gộp hai phép đầu thành một bước và viết $P(QR)$. Bạn có thể gộp hai phép sau và viết $(PQ)R$. Cả hai lần, vật đi qua đúng ba phép ấy theo đúng thứ tự ấy. Dấu ngoặc chỉ cho biết bạn nghỉ lấy hơi ở đâu.

::: figure fig:mtb-four-rules {fig=f7-04-four-rules-of-a-group width=1}
Bốn câu ấy bằng hình: không tích nào ra khỏi danh sách, có một phép không làm gì, mỗi phép có đường về, và dấu ngoặc chỉ cho biết bạn nghỉ lấy hơi ở đâu.
:::

::: definition def:mtb-group (Nhóm) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **nhóm (toán học)** là một tập hợp các phép mà bốn câu sau đều đúng: tập hợp khép kín, có một phép không làm gì, phép nào trong tập hợp cũng có đường về nằm trong tập hợp, và dấu ngoặc không quan trọng. Số phép trong nhóm gọi là *bậc* của nhóm.
:::

Chữ này có trước khi người ta dùng nó cho phân tử, và nghĩa của nó rộng hơn. Những thứ trong một nhóm không nhất thiết là phép đối xứng. Chúng có thể là các con số, hoặc các cách xáo một bộ bài. Chỉ cần bạn ghép được hai thứ thành một thứ thứ ba, và bốn câu ấy đúng. Tập math3:A3 đi theo con đường ấy. Chúng ta ở lại với những điều làm được bằng tay.

Vậy các phép của phân tử nào cũng là một nhóm. Đó là lí do Chương 2 chỉ cần rất ít cái tên cho rất nhiều phân tử: phần lớn các danh sách mà người ta có thể viết ra không phải là nhóm, và không phân tử nào có chúng.

::: figure fig:mtb-three-sets {fig=f7-04-three-sets-one-is-none width=1}
Ba tập hợp nhỏ cùng bảng của chúng. Hai tập đầu ở yên trong danh sách của mình. Ở tập thứ ba, có hai ô chứa những phép không có trong danh sách, nên tập này không phải là nhóm.
:::

::: example ex:mtb-four-sets (Bốn tập hợp, đem ra thử)
| Tập hợp | Có khép kín không? | Phép nào cũng có đường về? | Là nhóm? |
| ------------ | ------------------------ | ------------------------ | ------ |
| $E$, $C_2$ | có, $C_2C_2 = E$ | có, đường về của $C_2$ là chính nó | có |
| $E$, $C_3$, $C_3^2$ | có | có, $C_3$ và $C_3^2$ là một cặp | có |
| $E$, $\sigma_1$, $\sigma_2$ | không, $\sigma_1\sigma_2 = C_3$ | có, đường về của mỗi phép là chính nó | không |
| $E$, $C_3$ | không, $C_3C_3 = C_3^2$ | không, thiếu $C_3^2$ | không |

*Một câu là đủ.* Tập hợp nào vi phạm một trong bốn câu thì không phải là nhóm, và bạn không cần xem các câu còn lại. Hàng thứ ba cho thấy rằng phép nào cũng có đường về thì vẫn chưa đủ.
:::

## Đường về của hai phép {#sec:mtb-way-back}

Bạn đi một chiếc tất rồi xỏ một chiếc giày. Muốn quay lại như cũ, bạn cởi giày trước rồi mới cởi tất. Với các phép cũng thế. Đường về của "trước $R$, sau $Q$" là "trước đường về của $Q$, sau đường về của $R$":

$$ (QR)^{-1} = R^{-1}Q^{-1} . $$

Hãy thử bằng cách làm cả bốn liền nhau: $R^{-1}Q^{-1}QR$. Ở giữa là $Q^{-1}Q$, tức là không có gì. Khi đó còn lại $R^{-1}R$, và cũng là không có gì. Ở đây ta đã dời dấu ngoặc, điều đó được phép. Ta không hề đổi chỗ hai phép đứng cạnh nhau.

::: figure fig:mtb-way-back {fig=f7-04-way-back-pairs width=0.85}
Mỗi phép của ammonia cùng đường về của nó. Hai phép quay là một cặp. "Không làm gì" và ba phép gương thì tự là đường về của mình.
:::

::: misconception mis:mtb-brackets (Dấu ngoặc không quan trọng, vậy thứ tự không quan trọng)
**Có người nói:** "$P(QR) = (PQ)R$ nghĩa là tôi được làm các phép theo thứ tự nào cũng được."

**Sự thật:** Ở hai vế, các chữ đứng theo cùng một thứ tự. Chỉ có dấu ngoặc dời chỗ. Với $\sigma_1C_3 = \sigma_2$ và $C_3\sigma_1 = \sigma_3$, bạn có hai phép mà thứ tự là quan trọng (@sec:mtb-first-box), thế mà với chúng dấu ngoặc vẫn không quan trọng.

**Có hay gặp không?** Trong một nghiên cứu ở Đức, 143 sinh viên sẽ dạy toán ở trường tiểu học học hai tuần về nhóm rồi làm bài kiểm tra. Khoảng một nửa nói một cách tự tin rằng có quy tắc về dấu ngoặc là để người ta khỏi phải để ý đến thứ tự [@veith2022].

**Một phép thử cho chính bạn.** Hãy nói bằng lời. "Tất và giày, rồi áo khoác" với "tất, rồi giày và áo khoác" là cùng một buổi sáng. "Giày, rồi tất" thì là một buổi sáng khác.
:::

## Mỗi phép một lần {#sec:mtb-each-once}

Hãy nhìn một hàng bất kì trong bảng của ammonia, rồi nhìn một cột bất kì. Mỗi phép trong sáu phép đứng ở đó đúng một lần. Nó giống ô số trên báo. Có phải tình cờ không?

::: proposition prop:mtb-each-once (Mỗi phép một lần) {lean="none: một mệnh đề về bảng của một nhóm, được chứng tỏ trong những dòng ngay sau đó"}
Trong bảng của một nhóm, mỗi phép đứng đúng một lần trong mỗi hàng và đúng một lần trong mỗi cột.
:::

Hãy lấy hàng của $Q$, và giả sử có hai ô trong đó bằng nhau: $QR = QS$. Bây giờ hãy làm đường về của $Q$ sau cả hai. Ở vế trái, $Q^{-1}QR$ là $R$, và ở vế phải bạn được $S$. Vậy $R$ và $S$ là cùng một phép, và hai ô ấy là cùng một ô. Không phép nào có thể đứng hai lần trong hàng. Số ô của hàng bằng số phép, nên không còn chỗ để thiếu phép nào. Với cột, hãy làm đường về *trước* cả hai.

::: figure fig:mtb-each-once {fig=f7-04-each-once-in-a-row width=0.85}
Một cái bảng có lỗi. Ở một hàng, có một phép đứng hai lần, và cũng trong hàng ấy một phép khác bị thiếu. Hai cột cho biết ô nào trong hai ô bị sai.
:::

Chỉ hai dòng, và bạn có một công cụ. Khi điền bảng bằng tay, hãy tìm phép nào đứng hai lần. Hàng cho biết là có lỗi, và cột cho biết lỗi ở đâu. Bạn sẽ cần đến nó trong bài thực hành, vì trong ba mươi sáu ô rất dễ có một lần xoay bìa nhầm chiều.

Quy tắc này cũng điền giúp bạn một số ô. Nếu năm ô của một hàng đã đầy, thì ô thứ sáu đã biết.

::: pitfall pit:mtb-latin (Chỉ như ô số thì chưa đủ)
Một hình vuông mà mỗi kí hiệu đứng đúng một lần trong mỗi hàng và mỗi cột thì có luôn là bảng của một nhóm không? Không. Quy tắc này tìm ra nhiều lỗi, nhưng không phải mọi lỗi. Với năm kí hiệu, người ta điền được những hình vuông qua được phép thử này mà vẫn vi phạm quy tắc dấu ngoặc. Nếu bạn đã làm các phép trên một vật thật, thì quy tắc dấu ngoặc tự có sẵn. Nếu bạn nghĩ ra cái bảng trên giấy, bạn phải thử nó. (Ngay cả một cái bảng làm bằng tấm bìa thật cũng có thể qua được mà vẫn sai. @lab:mtb-triangle-table cho thấy hai kiểu lỡ tay mà quy tắc này không nhìn ra.)
:::

::: figure fig:mtb-is-it {fig=f7-04-check-is-it-a-group width=0.85}
Cho phần tự kiểm tra: những bước đi trên một đường các số nguyên, ghép với nhau bằng phép cộng.
:::

::: check chk:mtb-group
1. Hãy nhìn @fig:mtb-is-it. Các phần tử là các số nguyên, kể cả số âm, và "ghép lại" nghĩa là cộng. Đó có phải là nhóm không? Phép không làm gì là phép nào? Còn nếu bạn chỉ lấy các số lẻ?
2. Một phân tử có $S_4$ trong các phép của nó. Ít nhất nó còn phải có những phép nào khác?
3. Đường về của $C_3\,\sigma_1$ là phép nào? Hãy tìm bằng hai cách.
4. Một danh sách có $E$ và hai gương khác nhau làm với nhau góc 90°. Thiếu phép nào? Thêm phép ấy thì danh sách đã khép kín chưa?
:::
