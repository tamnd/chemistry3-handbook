---
title: Phần còn lại do tế bào làm
source: content/B3-molecular-biology-for-chemists/14-crispr/04-the-cell-does-the-rest.md
source_hash: 0ec0a17c
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta có một DNA với hai đầu rời. Protein đã làm tất cả những gì nó làm được. Điều xảy ra bây giờ quyết định mọi thứ, và nó do những kẻ khác làm.

## Một nhát cắt chưa phải là một lần chỉnh sửa {#sec:cpr-cut-is-not-edit}

Hãy cho Cas9 cùng một RNA dẫn đường và một DNA vào ống nghiệm. Sau một giờ, DNA nằm đó thành hai khúc. Sau một ngày, nó vẫn nằm đó thành hai khúc. Không chữ nào thay đổi. Bạn có một cái kéo và hai mảnh giấy, và văn bản trên đó vẫn là văn bản cũ.

Trong tế bào thì khác, vì ở đó hai đầu không bị bỏ nằm yên. Một nhiễm sắc thể thành hai khúc là một mối nguy: ở lần phân chia kế tiếp, một khúc có thể bị mất. Vì vậy tế bào có những enzyme đi tìm các đầu và nối chúng lại. Chúng đã làm việc này từ lâu trước khi có ai nghĩ đến Cas9, vì các tia và các sự cố cũng làm đứt DNA. *Và chính trong việc vá này mà các chữ thay đổi.*

::: figure fig:cpr-cut-is-not-the-edit {fig=b3-14-cut-is-not-the-edit width=1}
Ai làm gì? RNA dẫn đường nói ở đâu, và Cas9 cắt ở đó. Rồi các enzyme của tế bào vá vết cắt. Chỉ bước cuối cùng này mới thay đổi một văn bản, hoặc để nó như cũ.
:::

::: definition def:cpr-genome-editing (Sự chỉnh sửa bộ gen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự chỉnh sửa bộ gen** nghĩa là thay đổi một văn bản trong DNA của một tế bào sống ở một chỗ được chọn. Với Cas9, việc này có hai bước. Protein cắt, và tế bào vá vết cắt theo một cách để lại một văn bản khác.
:::

Bạn thấy vì sao từ *chỉnh sửa* hứa quá nhiều. Một biên tập viên gạch bỏ một từ và viết một từ hay hơn. Ở đây có người cắt trang giấy ở đúng dòng rồi đưa nó cho một người đóng sách. Người đóng sách không biết bạn muốn nói gì.

(Có những công cụ trẻ hơn thay một chữ mà không cắt cả hai mạch. Chúng gắn thêm một enzyme khác vào một Cas9 không còn cắt nữa, hoặc chỉ cắt một mạch. Chúng tôi bỏ chúng ra ngoài.)

## Hai cách vá {#sec:cpr-two-ways}

Hãy nhớ lại @sec:dmg-cut-fill-close. Khi *một* mạch bị hỏng, mạch kia vẫn còn cả văn bản, và chỗ trống được lấp mà không mất gì. Ở đây điều đó không giúp được, vì cả hai mạch bị cắt ở cùng một chỗ. *Thông tin bị thiếu có thể đến từ đâu?* Có hai câu trả lời, và mỗi câu là một cách vá.

**Dán hai đầu lại.** Các protein bám vào hai đầu và giữ chúng bên nhau, rồi một ligase khép các mạch. Không ai hỏi đến khuôn. Nếu hai đầu sạch thì cách này không mất gì. Nhưng nhiều khi hai đầu bị tỉa đi một chút trước đã, hoặc vài chữ được điền vào, và khi đó thì thiếu chữ hoặc thừa chữ. Chúng ta nói hai đầu được *nối*.

**Chép theo một khuôn.** Tế bào tìm một DNA khác có cùng văn bản ở cả hai bên vết cắt. Sau khi DNA được sao chép thì có một DNA như thế: người chị em, tức bản thứ hai của cùng nhiễm sắc thể. Đầu bị đứt ghép đôi với nó, và một polymerase viết dọc theo nó cái còn thiếu. Cách này chính xác. Nhưng nó cần thời gian và cần có người chị em, nên phần lớn tế bào chỉ làm được trong một phần cuộc đời của mình.

::: figure fig:cpr-two-ways {fig=b3-14-two-ways-to-mend width=1}
Hai cách vá một vết cắt. Bên trái, hai đầu được nối, và có thể mất vài chữ ở mối nối. Bên phải, chỗ hở được lấp theo một DNA thứ hai có cùng văn bản, và không nhìn thấy mối nối.
:::

Đây là chỗ mà một điều *mới* có thể được viết ra. Cách thứ hai chép bất cứ khuôn nào nó tìm thấy. Nếu ở đó có một khuôn mang cùng văn bản ở hai bên và một từ khác ở giữa, thì từ ấy cũng được chép theo. Vậy chính một polymerase viết, và nó đọc từ một DNA. *Protein mang RNA dẫn đường không bao giờ cầm một chữ nào trong tay.*

Một tế bào theo cách nào? Không ai chọn được bằng một lời nói. Điều đó tuỳ loại tế bào, tuỳ lúc trong đời của nó và tuỳ văn bản ở vết cắt. Trong phần lớn tế bào của chúng ta, phần lớn vết cắt được nối. Vì lí do đó mà làm hỏng một gen thì dễ, còn sửa lành một gen thì khó.

Việc ấy nhanh đến đâu, và tốt đến đâu? Một nhóm theo dõi bốn chỗ cắt trong tế bào người, từng giờ một [@brinkman2018]. Một nửa số vết cắt hở được vá sau 1,4; 3,9; 8,8 và 10,7 giờ, mỗi chỗ có thời gian riêng. Thế là chậm, nếu bạn nghĩ đến một ligase khép một mối nối trong vài giây. Và ở chỗ mà họ nghiên cứu kĩ nhất, việc vá không tốt. Nhiều nhất 28 trong 100 vết cắt được khép mà không có thay đổi, và có lẽ còn ít hơn.

Có một lí do thứ hai làm cho các thay đổi dồn lại. Khi một vết cắt được vá mà *không* có thay đổi, văn bản cũ trở lại. Vậy RNA dẫn đường lại khớp, và Cas9 có thể cắt lần nữa. *Chỉ một lỗi mới chấm dứt trò chơi.* Một đồng xu được tung cho đến khi ra mặt ngửa thì cuối cùng lúc nào cũng ra mặt ngửa.

## Trong khung hay ngoài khung {#sec:cpr-frame}

Bây giờ đến câu hỏi ở đầu chương. Một gen bị cắt, hai đầu được nối, và một số chữ bị mất hoặc được thêm vào. *Khung của văn bản có còn đúng không?*

Từ @sec:cdn-one-two-three, bạn biết điều gì quan trọng. Các từ có ba chữ. Nếu mất ba chữ, hay sáu chữ, thì thiếu một hoặc hai từ, một từ ở mối nối có thể là từ khác, và tất cả phần còn lại được đọc như trước. Nếu mất một chữ, hay hai chữ, thì mọi từ phía sau vết cắt đều sai. Phần lớn là chẳng bao lâu sau sẽ gặp một từ kết thúc.

::: example ex:cpr-frame (Câu trả lời thứ nhất: một trong ba)
**Mọi số nhỏ của số chữ bị mất đều thường gặp như nhau. Trong bao nhiêu phần số trường hợp thì khung còn đúng?** *Hãy xếp các số theo cái còn dư khi bạn chia chúng cho ba.*

*Xếp.* Các số 3, 6, 9 và cứ thế không để dư, và khung đúng. Các số 1, 4, 7 để dư một, và 2, 5, 8 để dư hai. Trong cả hai trường hợp ấy khung sai.

*Đếm.* Trong các số từ 1 đến 30, mỗi nhóm có mười số. Vậy tỉ lệ là $10/30 = 1/3$.

*Điều này nghĩa là gì?* Từ phép tính này, bạn sẽ dự kiến rằng cứ ba vết cắt được nối thì có một vết giữ khung như cũ. Bạn đã đoán 33 phần trăm? Vậy bạn đã dùng cùng giả định với chúng tôi: *mọi độ dài đều thường gặp như nhau.*
:::

Có đúng thế không? Phép tính không thể biết. Năm 2018, một nhóm đo điều đó, với khoảng hai nghìn chỗ cắt trong tế bào người và tế bào chuột [@shen2018]. Hai kết quả có ý nghĩa cho phép tính của chúng ta.

- **Một chữ thêm vào là chuyện thường gặp.** Từ 9 đến 30 phần trăm số văn bản bị thay đổi, tuỳ loại tế bào, chỉ có thêm đúng một chữ. Thêm một chữ thì *không bao giờ* giữ được khung.
- **Các chữ bị mất gần với phép tính.** Khi mất từ 1 đến 60 chữ, khung sai trong khoảng 66 phần trăm số trường hợp, tính trung bình trên các gen của chúng ta. (Đây không phải là đếm. Nó đến từ một mô hình được khớp với các số đếm.) Đó là hai trong ba, đúng như đã tính.

Vậy trước hết hãy bỏ các chữ thêm vào ra. Giả sử một phần tư mọi thay đổi là thêm chữ và ba phần tư là mất chữ. Khi đó khung còn đúng trong khoảng $0{,}75\times0{,}34 = 0{,}26$ số trường hợp, vì trong số ít trường hợp thêm nhiều hơn một chữ chỉ có vài trường hợp giữ được khung. *Khoảng một trong bốn, chứ không phải một trong ba.* Đó là câu trả lời thứ hai. Con số đo được thấp hơn vì có một loại lỗi được ưa hơn.

::: figure fig:cpr-frame-after {fig=b3-14-frame-after-the-cut width=1}
Ba cách nối cùng một vết cắt trong một văn bản tự đặt ra. Mất ba chữ: ít đi một từ, một từ ở mối nối là từ khác, và phần còn lại đúng. Mất một chữ hoặc thêm một chữ: mọi từ phía sau vết cắt đều thay đổi.
:::

Trong các phép đo này còn có thêm điều khác, và đó là phần gây ngạc nhiên hơn. Các chữ bị mất không phải do bốc thăm. Ở một chỗ của DNA, cùng vài kiểu mất ấy cứ trở lại, còn ở một chỗ khác thì là những kiểu khác [@vanoverbeek2016]. Trên giấy, dễ thấy một lí do. Nếu cùng hai hoặc ba chữ đứng ở cả hai bên vết cắt, hai đầu có thể ghép đôi với nhau qua các chữ ấy, và cái nằm ở giữa bị mất. *Ngẫu nhiên ở đây ít tiếng nói hơn người ta nghĩ. Văn bản ở vết cắt cũng tham gia quyết định.*

Và bây giờ là một lời cảnh báo. Không phải mọi thay đổi đều nhỏ. Đôi khi mất hàng nghìn chữ, hoặc một đầu bị nối vào một nhiễm sắc thể không phải của nó [@liu2021cuts]. Một phép thử chỉ đọc một trăm chữ quanh vết cắt sẽ không thấy điều đó. *Bạn tìm thấy cái mà bạn tìm, với cái cửa sổ mà bạn mở.*

::: check chk:cpr-frame
::: figure fig:cpr-check-frame {fig=b3-14-check-frame width=1}
Một văn bản tự đặt ra và bốn văn bản sau vết cắt và mối nối. Các từ ba chữ bắt đầu ở đầu bên trái.
:::

1. Với mỗi văn bản từ A đến D trong @fig:cpr-check-frame, hãy nói nó có nhiều hơn hay ít hơn văn bản đầu tiên bao nhiêu chữ.
2. Ở những văn bản nào thì phía sau vết cắt khung lại đúng?
3. Ở một trong số đó không có gì thay đổi. DNA này đã từng bị cắt chưa? Bạn có biết được không?
4. Một tế bào có hai bản của gen. Cả hai bị cắt, và mỗi bản được nối riêng. Trong một trăm trường hợp thì bao nhiêu trường hợp khung sai ở *cả hai*, nếu cứ bốn vết cắt được nối thì một vết giữ được khung?
:::
