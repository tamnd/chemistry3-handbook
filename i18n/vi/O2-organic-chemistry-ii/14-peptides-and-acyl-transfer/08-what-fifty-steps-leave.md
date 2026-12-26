---
title: Năm mươi bước để lại gì
source: content/O2-organic-chemistry-ii/14-peptides-and-acyl-transfer/08-what-fifty-steps-leave.md
source_hash: 5b8b394c
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì, một cái thước, một máy tính có phím logarit và giấy kẻ ô. Các câu chuyện trong Bảng 2 lấy từ hai bài viết về lịch sử peptide, và chúng tôi gõ lại từ đó [@mitchell2007; @purduepeptide2026]. Chưa có người nào làm thử bài này.

## Câu hỏi

Những người làm mạch thích kể về hiệu suất của một bước. Những người cần mạch thì hỏi cuối cùng trong bình có gì. Hai con số gắn với nhau qua @eq:ser-chain-yield. Bạn có đọc được con số thứ nhất từ con số thứ hai không? Và các con số trong những câu chuyện thật có khớp với nhau không?

## Bốn vạch và năm điểm {#sec:ser-lab-steps}

::: lab lab:ser-fifty-steps (Đọc hiệu suất của một bước từ đoạn cuối câu chuyện) {kind=data data=chain-yields}

*Bảng 1. Phần các mạch tốt, tính từ $Y = y^n$. Hai ô còn trống.*

| Số bước $n$ | $y = 0{,}90$ | $y = 0{,}95$ | $y = 0{,}99$ | $y = 0{,}995$ |
| ------ | ------ | ------ | ------ | ------ |
| 10 | 35% | 60% | 90% | 95% |
| 20 | 12% | 36% | 82% | 90% |
| 50 | 0,5% | 7,7% | 61% | ______ |
| 100 | 0,003% | 0,6% | ______ | 61% |

*Bảng 2. Năm câu chuyện. Số mối nối ít hơn số mắt xích một đơn vị.*

| Câu chuyện | Mắt xích | Mối nối | Phần còn lại ở cuối |
| ------------------------------------- | -------- | -------- | ---------------- |
| A: một peptide trong bình, làm sạch sau mỗi bước | 5 | 4 | 7% |
| B: oxytocin trong bình, một cách về sau và tốt hơn | 9 | 8 | 38% |
| C: bradykinin trên hạt nhựa, lần đầu | 9 | 8 | 32% |
| D: bradykinin trên hạt nhựa, về sau | 9 | 8 | 68% |
| E: ribonuclease trên hạt nhựa | 124 | 123 | 17% |

**Việc của bạn.**

1. **Hai ô trống.** Hãy điền chúng trong Bảng 1.
2. **Làm cho nó thẳng.** Vẽ số bước sang phải, từ 0 đến 100, và $\log_{10} Y$ theo chiều đứng, từ 0 xuống −2,5. Vẽ bốn cột thành các điểm. Vì sao mỗi hiệu suất cho một vạch thẳng đi qua gốc?
3. **Độ dốc nói gì.** Hãy đọc độ dốc của vạch cho $y = 0{,}95$. Đổi nó trở lại thành $y$.
4. **Một mạch trăm bước.** Bạn muốn một nửa số mạch là tốt. Hãy vẽ vạch bạn cần, và tính $y$ của nó. Với một phần mười thì $y$ nào là đủ?
5. **Những câu chuyện thật.** Hãy tính $y$ trung bình của một mối nối cho A đến E. Xếp chúng theo thứ tự.
6. **Một câu dưới ánh đèn.** Một trong hai bài viết nói rằng E có 369 phản ứng hoá học, hiệu suất cuối cùng là 17%, và mỗi bước cho xấp xỉ 99%. Hãy tính $0{,}99^{369}$. Với một phản ứng, $y$ nào khớp với 17%? Câu ấy có sai không?
7. **Một con số không có ở đó.** Năm 1965, một nhóm ở Trung Quốc làm ra insulin từ các mắt xích của nó. Bài chúng tôi đọc kể về hơn 200 bước và về những tinh thể ở cuối. Bài ấy không cho biết phần còn lại của cả quá trình [@sun2015]. $0{,}95^{200}$ sẽ là bao nhiêu? Vì sao bạn *không được* dùng công thức này ở đây? (Hai mạch được làm từ những mảnh, và các mảnh được nối lại sau.)

**Bạn sẽ thấy gì.** Logarit biến một mất mát lặp đi lặp lại thành một vạch thẳng, và một chữ nhỏ như "xấp xỉ" có thể giấu một thừa số bằng bảy.
:::

## Nếu các điểm của bạn không khớp

Nếu các vạch của bạn cong, bạn đã vẽ $Y$ chứ không phải logarit của nó. Nếu logarit của 7% ra số dương, bạn đã dùng 7 chứ không phải 0,07. Nếu E rơi xa xuống dưới tờ giấy, hãy nhìn trục nằm ngang: 123 nằm ngoài 100, và bạn phải kéo dài vạch hoặc tính.

## Trả lời cho các bước

Hãy dừng ở đây nếu câu trả lời của chính bạn chưa nằm trên giấy.

*Bước 1.* $0{,}995^{50} = 78$% và $0{,}99^{100} = 37$%.

*Bước 2.* $\log_{10} Y = n \log_{10} y$. Logarit của $y$ là một con số cố định, nên đây là một vạch thẳng đi qua gốc với độ dốc ấy. Bốn độ dốc là −0,0458; −0,0223; −0,00436 và −0,00218 cho mỗi bước.

*Bước 3.* Chẳng hạn, từ 0 đến 100 bước, vạch đi xuống đến −2,23. Vậy $\log_{10} y = -0{,}0223$, và $y = 0{,}95$.

*Bước 4.* Với một nửa: $0{,}5^{1/100} = 0{,}9931$, tức 99,3%. Với một phần mười: $0{,}1^{1/100} = 0{,}977$, tức 97,7%.

*Bước 5.* A: $0{,}07^{1/4} = 0{,}51$. B: $0{,}38^{1/8} = 0{,}89$. C: $0{,}32^{1/8} = 0{,}87$. D: $0{,}68^{1/8} = 0{,}95$. E: $0{,}17^{1/123} = 0{,}986$. Thứ tự là A, C, B, D, E. Mạch dài nhất có các mối nối tốt nhất, và nó buộc phải thế. Với các mối nối của D, một mạch 124 mắt xích chỉ còn 0,3%.

*Bước 6.* $0{,}99^{369} = 2{,}5$%. Con số ấy nhỏ hơn 17% bảy lần. Hiệu suất khớp là $0{,}17^{1/369} = 0{,}9952$, tức 99,5%. Câu ấy không sai, vì "xấp xỉ 99%" rất có thể nghĩa là 99,5%. Nhưng nếu bạn đem nó ra tính, bạn lệch đi bảy lần. Khi một con số nằm dưới một luỹ thừa, hãy hỏi thêm một chữ số nữa.

*Bước 7.* $0{,}95^{200} = 0{,}0035$%. Công thức dành cho một mạch lớn lên từng mối nối một. Khi các mảnh được làm song song rồi nối lại sau, không phải bước nào cũng làm trên cùng một mạch. Chỉ các bước trong *dãy nối tiếp dài nhất* mới tính, những bước khác thì không. Trong phần bài tập, bạn tính xem điều này giúp được bao nhiêu. Câu trả lời trung thực về phần còn lại là: chúng ta không biết.

Với E còn một lời cảnh báo. Làm sao đếm một mạch "tốt" có 124 mắt xích, khi một mạch thiếu một mắt xích trông gần như y hệt? Trong những năm ấy, không ai chắc được. Một bài viết về sau kể cùng công trình ấy đã đo xem sản phẩm làm việc tốt đến đâu, và được 78% của enzyme tự nhiên [@gutte1971]. Hiệu suất ở cuối chỉ tốt bằng phép thử đã gọi nó là "tốt".
