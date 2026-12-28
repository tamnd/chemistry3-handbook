---
title: Ghi chú
source: content/A3-instrumental-analysis/02-noise/notes.md
source_hash: 80b74255
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}

Nhiễu hạt và nhiễu của một sợi dây ấm ra đời cách nhau mười năm. Năm 1918, Walter Schottky viết về những dòng điện tự thay đổi [@schottky1918]. Năm 1928, hai bài báo đứng liền nhau trong cùng một số của tạp chí *Physical Review*. John B. Johnson đã đo độ run của các vật dẫn ấm [@johnson1928], còn Harry Nyquist đã tính ra nó từ lí thuyết nhiệt [@nyquist1928]. Chúng tôi đã đọc phần tóm tắt của hai bài sau, còn bài đầu tiên thì chỉ đọc nhan đề.

:::

::: note {for=history}

Phần tóm tắt của Johnson có một con số mà bạn kiểm tra được. Với một bộ khuếch đại cho qua dải 5000 Hz, bài báo cho $V^2/R = 0{,}8\times 10^{-16}$ W. Theo @eq:noi-warm thì đó là $4\,k_\mathrm{B}\,T\,\Delta f = 4 \times 1{,}38\times 10^{-23} \times 298 \times 5000 = 0{,}82\times 10^{-16}$ W. Ông còn dùng công thức theo chiều ngược lại. Từ mức nhiễu đo được, ông tìm ra hằng số Boltzmann, gần với giá trị được chấp nhận thời ấy [@johnson1928].

:::

::: note {for=history}

Năm 1942, Selig Hecht, Simon Shlaer và Maurice Pirenne hỏi rằng người ta nhìn thấy được ít nhất bao nhiêu photon. Trước đó, người ta nghĩ rằng ánh sáng của một chớp sáng yếu là không đổi, còn con người thì thay đổi. Phần tóm tắt của họ nói ngược lại: ở giới hạn, chính ánh sáng thay đổi. Từ dạng của các câu trả lời, họ tìm ra rằng bắt được 5 đến 8 photon là đủ để thấy một chớp sáng [@hecht1942]. Chúng tôi đã đọc phần tóm tắt, không đọc toàn bài.

:::

## Các con số của chúng tôi

- **Các bản ghi do chúng tôi đặt ra** được một chương trình tạo ra với hạt giống ngẫu nhiên cố định, nên lần nào chúng cũng giống nhau. Nhiễu của một số đếm lấy từ phân bố Poisson, còn mọi nhiễu trắng khác lấy từ đường cong hình chuông. Nhiễu chậm giữ lại 96 phần trăm của mỗi giá trị cho giá trị tiếp theo. Nhiễu nhấp nháy có thật thì có dạng khác.
- **Dòng tối** trong @fig:noi-dark-cold bắt đầu từ 900 electron ở 20 °C, con số do chúng tôi đặt ra. Ở −20 °C chúng tôi lấy 27. Quy tắc đứng sau là dòng tối của một đầu dò silicon đi theo một nửa khe năng lượng của silicon, 0,56 eV trong số 1,12 eV. Nhiều đầu dò có thật đi theo một con số khác, và tờ thông số của nhà sản xuất cho biết con số ấy.
- **Dải và thời gian.** "Dải 1 Hz là nhìn trong nửa giây" đúng cho một cái máy lấy trung bình đơn giản trong thời gian $t$: khi đó $\Delta f = 1/(2t)$. Các bộ lọc khác có hệ số khác, nhưng gần với hệ số này.
- **Đường nền có thật** là bản ghi của chất chuẩn loãng nhất trong `data/F5/liquid-chromatogram` [@fischer2023], từ 12 đến 15 phút: 282 số đọc. Đường nền đi xuống 172 đơn vị mỗi phút. Sau khi chúng tôi bỏ đường thẳng ấy đi, các số đọc phân tán 28 đơn vị, và một số đọc cách số đọc bên cạnh 16 đơn vị (tính theo căn bậc hai của trung bình các bình phương). Chúng tôi chưa hỏi các tác giả về điều này.
- **Phép làm trơn** được tính cho một pic hình chuông. Bảng ấy thay đổi theo hình dạng và bề rộng của pic.
- **Bài thực hành** là một mô phỏng với bốn con số do chúng tôi đặt ra, và chúng nằm trong đoạn văn phía trên bảng của bài. Chưa có người nào làm bài thực hành này.
- **Ngôi sao** cấp 0 được tính từ 3640 Jy và một dải rộng bằng 0,16 bước sóng ở giữa dải [@wikipediamagnitude2026]. Đó là $3640\times 10^{-26} \times 0{,}16/(6{,}63\times 10^{-34}) = 8{,}8\times 10^{9}$ photon.

## Một câu hỏi còn mở

Nhiễu chậm từ đâu mà ra? Nhiễu trắng có một lí do đơn giản, đó là các hạt của ánh sáng và của điện. Còn loại nhiễu dốc lên về phía tần số thấp thì người ta đã gặp trong rất nhiều thứ khác nhau, và nguồn của chúng tôi không nêu một lí do duy nhất nào cho tất cả [@wikipediaflickernoise2026]. Vì thế với một đầu dò mới, không ai tính được nó từ một công thức. Phải đo.

## Chương này dẫn đến đâu

Chương 3 lấy độ phân tán của mẫu trắng và hỏi một tín hiệu có thể nhỏ đến đâu trước khi không ai nên tin nó nữa. Trong Chương 4, cái bóng của một khe giữ vai mà cửa sổ giữ trong chương này. Khe hẹp cho một vạch sắc nét và ít photon, khe rộng cho nhiều photon và một vạch bẹt. Mẫu trắng đặt giữa hai mẫu trở lại trong Chương 12, khi một phòng thí nghiệm phải tin được kết quả của cả một tuần.

Các số đếm của một chất phóng xạ phân tán ra sao là chuyện của hoá học hạt nhân, và định luật vẫn là một. Cách tách một bản ghi thành các tần số nằm trong tập N8 của bộ Mathematics 3.0.

## Hãy trò chuyện

1. Hai người bạn cùng đo một mẫu nước. Một người có độ phân tán 0,1 và uống cà phê giữa các lần đọc. Người kia có độ phân tán 0,5 và lần nào cũng đọc một mẫu trắng. Bạn muốn lấy kết quả của ai?
2. Một người bán hàng nói: "Máy của chúng tôi không có chút nhiễu nào." Bạn hỏi người ấy điều gì?
3. Khi bạn so mùa hè này với mùa hè trước, cái gì là tín hiệu và cái gì là nhiễu? Bạn muốn có bao nhiêu mùa hè?

Và một điều để cho mọi người xem, chỉ cần một đồng xu: mỗi người quanh bàn tung một đồng xu mười sáu lần và đếm số lần ngửa. Viết các con số cạnh nhau. Hãy hỏi đồng xu của ai bị lỗi. Không có trẻ nào dưới sáu tuổi ở bàn, và sau đó đếm lại các đồng xu.
