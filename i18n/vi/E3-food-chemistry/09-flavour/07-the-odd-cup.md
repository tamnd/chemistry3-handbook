---
title: Cái cốc khác
source: content/E3-food-chemistry/09-flavour/07-the-odd-cup.md
source_hash: 42a13374
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hãng làm đồ uống đã thay đổi một bước trong bếp. "Sẽ không ai nhận ra đâu," người nấu nói. "Ai cũng sẽ nhận ra," người bán nói. Cả hai đều tin chắc, và chưa ai hỏi một người nào. Làm sao bạn tìm ra câu trả lời, và làm sao để sự may rủi không trả lời thay cho mọi người?

::: lab lab:nos-odd-one-out (Họ biết, hay họ đoán?) {kind=data data=none}

**Người ta đã làm gì.** Không ai làm gì cả. Đây là một bài thực hành trên giấy. Những người nếm, các thứ nước uống và các câu trả lời đều tự nghĩ ra, và không ai phải nếm hay ngửi thứ gì cho bài này. Chỉ có phép tính là thật.

**Phép thử tự nghĩ ra.** Bốn mươi người, mỗi người nhận ba cái cốc mang chữ A, B và C. Hai cốc đựng thứ nước cũ và một cốc đựng thứ mới, hoặc ngược lại. Vậy có một cốc khác hai cốc kia. Mỗi người nói tên cốc khác ấy. Ai không biết thì phải đoán. Chỗ của cốc khác thay đổi từ người này sang người kia.

**Các câu trả lời.** Trong mỗi cặp chữ, chữ đầu là cốc khác và chữ sau là câu trả lời. Với người 1, cốc khác là B, và người ấy nói A.

| Người | Cốc khác và câu trả lời |
| ------------ | ------------------------------------------------ |
| 1 đến 10 | BA BB BB AB CA CC AB BA AC AA |
| 11 đến 20 | CC AA AB AA AC CC BA AA AA BA |
| 21 đến 30 | CB CC AB BA BB BA BB BB CB BA |
| 31 đến 40 | BC AA CA AA AA CC CB CC CB CC |

**Nhóm thứ hai.** Một hãng khác chỉ hỏi mười hai người, với hai thứ nước uống khác.

| Người | Cốc khác và câu trả lời |
| ------------ | ------------------------------------------------ |
| 1 đến 12 | CC AB BC CB CC BB BC BB AA CB AB AA |

**Phần việc của bạn.**

1. **Dự đoán.** Trước khi đếm: nếu bốn mươi người đều đoán mò thì theo bạn có bao nhiêu câu trả lời đúng?
2. **Đếm.** Trong bốn mươi người có bao nhiêu người đúng? Trong mười hai người có bao nhiêu? Hãy viết cả hai dưới dạng một phần của tất cả.
3. **Xem cách bố trí.** Trong bốn mươi lần, cốc khác là A, là B, là C bao nhiêu lần? Mọi người nói A, B, C bao nhiêu lần? Vì sao việc này đáng xem?
4. **Hỏi sự may rủi.** @fig:nos-chance cho thấy bốn mươi người chỉ đoán mò thì mỗi số câu đúng xảy ra thường đến đâu. Họ được bằng con số bạn đã đếm, hoặc nhiều hơn, thường đến đâu? Với mười hai người, xác suất để có sáu câu đúng trở lên là 0,18.
5. **Quyết định.** Hãy thống nhất một giới hạn *trước khi* nhìn, chẳng hạn 0,05. Bạn nói gì về mỗi phép thử trong hai phép thử?
6. **Đánh giá.** Phép thử thứ nhất cho phép nói câu nào trong ba câu này? "Một nửa số người phân biệt được hai thứ nước." "Có những người phân biệt được chúng." "Mọi người thích thứ nước mới hơn."

:::

::: figure fig:nos-forty-votes {fig=e3-09-lab-forty-votes width=1}
Bốn mươi câu trả lời vẽ thành thẻ. Chữ lớn là câu trả lời, chữ nhỏ là cốc khác. Tất cả đều tự nghĩ ra.
:::

::: figure fig:nos-chance {fig=e3-09-lab-chance-or-not width=1}
Bốn mươi người đoán mò, và mỗi người có một phần ba cơ hội đoán trúng. Các cột cho thấy mỗi số câu đúng xảy ra thường đến đâu. Các cột sẫm từ 20 trở lên cộng lại là 2,1 %. Tính bằng phân bố nhị thức.
:::

## So sánh

Hãy làm phần của bạn trước. Đây là các con số của chúng tôi.

- **Dự đoán.** Cứ ba người thì một người đúng nhờ may. Với bốn mươi người, trung bình là 13,3 (@def:cha-binomial).
- **Đếm.** 20 trong 40 người đúng, và 6 trong 12 người đúng. Ở cả hai phép thử, đó là một nửa.
- **Cách bố trí.** Cốc khác là A 14 lần, B 13 lần và C 13 lần. Mọi người nói A 17 lần, B 13 lần và C 10 lần. Nếu cốc khác lần nào cũng là A thì một nhóm người thích chữ A sẽ trông như một nhóm chuyên gia.
- **Sự may rủi.** Bốn mươi người đoán mò được 20 câu đúng trở lên trong 2,1 % số phép thử như thế. Mười hai người đoán mò được 6 câu đúng trở lên trong 18 %, tức là trong sáu phép thử thì có hơn một.
- **Quyết định.** Với giới hạn 0,05, ta nói về cặp nước thứ nhất: may mắn là một lời giải thích kém, và ta coi như hai thứ nước phân biệt được. Về cặp thứ hai ta nói: ta không biết. Ta *không* nói rằng hai thứ nước này là một.
- **Đánh giá.** Chỉ câu thứ hai là được phép. Một nửa số câu trả lời là đúng, nhưng trong đó có cả những người gặp may. Nếu một phần $s$ số người biết, và số còn lại đoán mò, thì phần câu trả lời đúng là $s + (1-s)/3$. Cho biểu thức này bằng $1/2$ thì $s = 1/4$. Vậy khoảng mười trong bốn mươi người đã biết, và mười người nữa gặp may. Còn điều trong câu thứ ba thì chưa ai hỏi.

**Số liệu loại bỏ điều gì.** Với một nguy cơ sai nhỏ, chúng loại bỏ ý cho rằng cả bốn mươi người đều đoán mò.

**Số liệu không nói được điều gì.** Chúng không nói được ai đã biết và ai gặp may. Chúng không nói chỗ khác nhau là gì, và có ai bận tâm đến nó không. Và một phép thử với mười hai người mà không tìm thấy gì thì chưa chứng tỏ rằng không có gì. Nó quá nhỏ để thấy được nhiều: @exr:nos-how-many-tasters có các con số.

Chưa có người nào làm bài thực hành này với chương sách trong tay. Một chương trình đã đếm các câu trả lời và tính các xác suất.
