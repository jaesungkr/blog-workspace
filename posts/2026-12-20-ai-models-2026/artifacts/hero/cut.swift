import Foundation
import Vision
import CoreImage
import ImageIO
// 사용법: cut 입력 출력 x y w h (왼쪽 위 기준 영역)
let a = CommandLine.arguments
let src = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let x = Double(a[3])!, y = Double(a[4])!, w = Double(a[5])!, h = Double(a[6])!
let H = src.extent.height
let crop = src.cropped(to: CGRect(x: x, y: H - y - h, width: w, height: h)).transformed(by: CGAffineTransform(translationX: -x, y: -(H - y - h)))
let ctx = CIContext()
let cg = ctx.createCGImage(crop, from: CGRect(x: 0, y: 0, width: w, height: h))!
let handler = VNImageRequestHandler(cgImage: cg)
let req = VNGenerateForegroundInstanceMaskRequest()
try handler.perform([req])
guard let r = req.results?.first else { print("no mask"); exit(1) }
print(a[2], "instances", r.allInstances.count)
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: handler, croppedToInstancesExtent: false)
try ctx.writePNGRepresentation(of: CIImage(cvPixelBuffer: buf), to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
