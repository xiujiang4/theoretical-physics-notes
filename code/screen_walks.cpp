// Read short, unheaded graph6 from stdin; emit every graph that could have
// average mixing rank at most two. Omitting graphs is certified by an integer
// minor nonzero modulo P. No floating-point arithmetic is used.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
constexpr int MAX_N = 24;
constexpr int P = 1000003;
using Vector = std::array<int, MAX_N>;
using Matrix = std::array<Vector, MAX_N>;
using Neighbors = std::array<std::uint32_t, MAX_N>;
int population(std::uint32_t z) { return __builtin_popcount(z); }

Neighbors decode(const std::string& line, int n) {
    if (n < 1 || n > MAX_N ||
        line.size() != 1 + static_cast<std::size_t>((n*(n-1)/2+5)/6))
        throw std::runtime_error("expected unheaded, short graph6, 1..24 vertices");
    for (const char c : line)
        if (c < '?' || c > '~') throw std::runtime_error("invalid graph6 character");
    Neighbors adj{};
    int bit = 0;
    for (int j=1; j<n; ++j) for (int i=0; i<j; ++i, ++bit) {
        if ((line[1+bit/6]-63) & (1 << (5-bit%6))) {
            adj[i] |= 1u << j;
            adj[j] |= 1u << i;
        }
    }
    return adj;
}

struct AffineLineTest {
    int n;
    int pivot = -1;
    Vector direction{};
    bool accepts(const Vector& v) {
        if (pivot == -1) {
            for (int i=1; i<n; ++i) if (v[i] != v[0]) {
                pivot = i;
                for (int j=0; j<n; ++j) direction[j] = v[j]-v[0];
                break;
            }
            return true;
        }
        for (int i=1; i<n; ++i) {
            const long long determinant =
                static_cast<long long>(direction[pivot])*(v[i]-v[0]) -
                static_cast<long long>(direction[i])*(v[pivot]-v[0]);
            if (determinant % P != 0) return false;
        }
        return true;
    }
};

bool survives(const Neighbors& adj, int n) {
    AffineLineTest test{n};
    Vector degree{}, triangle{};
    for (int i=0; i<n; ++i) degree[i] = population(adj[i]);
    test.accepts(degree);
    // diag(A^3): twice the number of triangles containing each vertex.
    for (int i=0; i<n; ++i) {
        for (unsigned s=adj[i]; s; s &= s-1)
            triangle[i] += population(adj[i] & adj[__builtin_ctz(s)]);
    }
    if (!test.accepts(triangle)) return false;
    Matrix prev{};
    for (int i=0; i<n; ++i)
        for (int j=0; j<n; ++j) prev[i][j] = population(adj[i] & adj[j]);
    // A^4 has diagonal equal to the squared row lengths of A^2.
    Vector fourth{};
    for (int i=0; i<n; ++i)
        for (int j=0; j<n; ++j) fourth[i] += prev[i][j]*prev[i][j];
    if (!test.accepts(fourth)) return false;
    for (int k=3; k<n; ++k) {
        Matrix next{};
        for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) {
            int total = 0;
            for (unsigned s=adj[i]; s; s &= s-1) total += prev[__builtin_ctz(s)][j];
            next[i][j] = total % P;
        }
        prev = next;
        if (k >= 5) {
            Vector diagonal{};
            for (int i=0; i<n; ++i) diagonal[i]=prev[i][i];
            if (!test.accepts(diagonal)) return false;
        }
    }
    return true;
}
}

int main() {
    std::ios::sync_with_stdio(false);
    std::string line;
    long long inputs=0, candidates=0;
    try {
        while (std::getline(std::cin, line)) {
            if (line.empty()) throw std::runtime_error("empty graph6 line");
            const int n = static_cast<unsigned char>(line[0])-63;
            const auto adj = decode(line,n);
            ++inputs;
            if (survives(adj,n)) {
                ++candidates;
                std::cout << line << '\n';
            }
        }
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
    std::cerr << "walk screen: " << inputs << " inputs, " << candidates << " candidates\n";
}
