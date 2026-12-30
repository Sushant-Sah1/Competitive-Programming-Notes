# Fraction

For comparing fractions without decimals.

```cpp
struct fraction
{
    long long num;
    long long den;

    bool operator<(const fraction& other) const{
        return num*other.den<den*other.num;
    }
};
```

- num and den must be positive
- num*den must fit in long long (1e9*1e9 fits)
- 1/2 and 2/4 are the same key in a map
