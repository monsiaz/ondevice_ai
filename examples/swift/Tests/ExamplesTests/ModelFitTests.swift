import Testing
@testable import Examples

private let gibibyte: Int64 = 1 << 30
private let small = CatalogModel(name: "Small", downloadBytes: 700_000_000, minimumMemoryBytes: 3 * gibibyte + gibibyte / 4)
private let large = CatalogModel(name: "Large", downloadBytes: 1_800_000_000, minimumMemoryBytes: 6 * gibibyte + gibibyte / 4)

@Test func aPhoneSoldWithEightGigabytesRunsBothModels() {
    let phone = Device(memoryBytes: 7_950_000_000, freeStorageBytes: 20 * gibibyte)
    #expect(phone.fit(of: large) == .fits)
    #expect(phone.recommended(from: [small, large]) == large)
}

@Test func sixGigabytesAreTooFewForTheLargeModel() {
    let phone = Device(memoryBytes: 6 * gibibyte, freeStorageBytes: 20 * gibibyte)
    #expect(phone.fit(of: large) == .needsMoreMemory(missingBytes: gibibyte / 4))
    #expect(phone.recommended(from: [small, large]) == small)
}

@Test func aFullPhoneCannotStoreTheDownload() {
    let phone = Device(memoryBytes: 8 * gibibyte, freeStorageBytes: 500_000_000)
    #expect(phone.fit(of: small) == .needsMoreStorage(missingBytes: 200_000_000))
    #expect(phone.recommended(from: [small, large]) == nil)
}
