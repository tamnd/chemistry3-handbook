---
title: Diện tích
source: content/F1-mathematics-for-chemists/05-areas/index.md
source_hash: 514acd70
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:are-ice-question {fig=f1-05-ice-question width=1}
Một mol nước đá, 18 g, trước và sau khi ấm lên. Bao nhiêu nhiệt đã vào? Hai người đã tính, và họ không đồng ý với nhau.
:::

Một phòng thí nghiệm lấy một khối nước đá 18,0 g, tức là một mol, ra khỏi buồng lạnh. Khối ấy đang ở 20 K, tức là −253 °C. Người ta làm nó ấm dần đến nhiệt độ nóng chảy, 273 K, và đo nhiệt đi vào.

Bạn có nói trước được sẽ cần bao nhiêu nhiệt không? Bạn cần một con số, đó là *nhiệt dung* của khối: lượng nhiệt làm nó ấm lên một kelvin. Bảng tra có con số ấy. Ở nhiệt độ nóng chảy, nó là 37,8 J/K [@iapws2009].

Một người bạn của bạn làm phép nhân. Khối nước đá ấm lên 253 K, và 37,8 J/K nhân với 253 K là khoảng 9,6 kJ. Một người bạn khác nhìn xuống phía dưới của cùng bảng ấy. Chị ấy nói ở 20 K, nhiệt dung là 2,0 J/K, và với con số này thì chỉ có 0,5 kJ. Trước khi ngắm kĩ @fig:are-ice-question, bạn hãy bỏ phiếu:

1. 9,6 kJ. Người ta dùng giá trị ở nhiệt độ nóng chảy.
2. 0,5 kJ. Người ta dùng giá trị lúc bắt đầu.
3. Ở giữa hai số ấy, và lấy trung bình của 2,0 và 37,8 là được.
4. Ở giữa hai số ấy, và ta cần nhiều hàng hơn của bảng.

Không ai nhân sai cả. Nhưng con số mà họ đem nhân không đứng yên trên suốt chặng đường. Cứ thêm một kelvin là nó lại lớn thêm. Trong hoá học, chuyện này xảy ra luôn luôn: dòng điện của một viên pin giảm trong lúc pin chạy, áp suất của một chất khí giảm trong lúc khí giãn ra, và phản ứng chậm lại trong lúc sản phẩm nhiều lên. Lần nào cũng có người hỏi về *cái toàn bộ*: điện tích, công, lượng chất.

Chương 4 đi từ cái toàn bộ đến tốc độ. Chương này đi ngược trở lại. Nếu bạn từng gặp dấu $\int$ và từng sợ nó, hãy nhìn lại nó ở đây. Nó nói "hãy cộng các dải lại", và bạn sẽ cộng những dải thật trước khi gặp nó.

## Mục tiêu

Sau chương này bạn có thể:

- nói diện tích dưới một đường cong có nghĩa gì, kèm đơn vị, với hai trục bất kì;
- giữ một diện tích như thế ở giữa một tổng quá nhỏ và một tổng quá lớn;
- đi từ độ dốc đến diện tích rồi quay lại;
- tìm diện tích cho những công thức mà hoá học dùng, như $1/V$ và $\mathrm{e}^{-kt}$;
- lấy diện tích từ một bảng số đo hoặc từ một đỉnh, và nói nó tốt đến đâu.

## Bạn đã sẵn sàng chưa?

1. 36,0 J/K nhân với 10 K bằng bao nhiêu, kèm đơn vị?
2. Một hình chữ nhật rộng 5 cm và cao 3 cm có diện tích bao nhiêu? Còn một tam giác cũng rộng và cao như thế?
3. Độ dốc của $x^2$ là $2x$. Độ dốc của $x^3$ và của $\ln x$ là gì? Tấm thẻ ở @sec:slo-card có cả hai.
4. Một dòng điện 2 A chạy trong 60 s. Bao nhiêu điện tích đã đi qua? Một ampe là một culông trong mỗi giây.
5. $\ln 10 - \ln 5$ viết thành một logarit thì là gì?

Đáp án là \qty{360}{J}, vì K giản ước; \qty{15}{cm^2} và \qty{7.5}{cm^2}; $3x^2$ và $1/x$; \qty{120}{C}; $\ln 2$.

## Dự đoán

Một thiết bị tách các chất trong hỗn hợp vẽ cho mỗi chất một đỉnh. Đỉnh A cao và hẹp. Đỉnh B chỉ cao bằng một nửa, nhưng rộng hơn. Đỉnh nào ứng với nhiều chất hơn? Hay là chưa thể nói được? Hãy viết câu trả lời ra giấy, kèm một lí do. @sec:area-from-data sẽ trở lại với nó.
