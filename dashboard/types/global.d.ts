/// <reference types="react" />

// Node.js process environment declaration
declare namespace NodeJS {
  interface ProcessEnv {
    NEXT_PUBLIC_API_URL?: string;
    NODE_ENV: 'development' | 'production' | 'test';
    [key: string]: string | undefined;
  }
}

declare var process: {
  env: NodeJS.ProcessEnv;
};

// Suppress TypeScript errors for recharts children
declare module 'recharts' {
  export const ResponsiveContainer: any;
  export const LineChart: any;
  export const Line: any;
  export const BarChart: any;
  export const Bar: any;
  export const ScatterChart: any;
  export const Scatter: any;
  export const XAxis: any;
  export const YAxis: any;
  export const ZAxis: any;
  export const CartesianGrid: any;
  export const Tooltip: any;
  export const Legend: any;
  export const Cell: any;
  export const Area: any;
  export const AreaChart: any;
  export const PieChart: any;
  export const Pie: any;
  export const RadarChart: any;
  export const Radar: any;
  export const ComposedChart: any;
  export const ReferenceLine: any;
  export const ReferenceArea: any;
  export const Brush: any;
}

declare module 'lucide-react' {
  import * as React from 'react';
  
  export interface IconProps extends React.SVGProps<SVGSVGElement> {
    size?: number | string;
    color?: string;
    strokeWidth?: number | string;
  }
  
  export const Activity: React.FC<IconProps>;
  export const AlertCircle: React.FC<IconProps>;
  export const AlertTriangle: React.FC<IconProps>;
  export const ArrowDown: React.FC<IconProps>;
  export const ArrowLeft: React.FC<IconProps>;
  export const ArrowRight: React.FC<IconProps>;
  export const ArrowUp: React.FC<IconProps>;
  export const BarChart2: React.FC<IconProps>;
  export const BarChart3: React.FC<IconProps>;
  export const Brain: React.FC<IconProps>;
  export const Check: React.FC<IconProps>;
  export const CheckCircle: React.FC<IconProps>;
  export const ChevronDown: React.FC<IconProps>;
  export const ChevronLeft: React.FC<IconProps>;
  export const ChevronRight: React.FC<IconProps>;
  export const ChevronUp: React.FC<IconProps>;
  export const Circle: React.FC<IconProps>;
  export const Clock: React.FC<IconProps>;
  export const Database: React.FC<IconProps>;
  export const Download: React.FC<IconProps>;
  export const Eye: React.FC<IconProps>;
  export const FileText: React.FC<IconProps>;
  export const Filter: React.FC<IconProps>;
  export const GitBranch: React.FC<IconProps>;
  export const Globe: React.FC<IconProps>;
  export const Hash: React.FC<IconProps>;
  export const Home: React.FC<IconProps>;
  export const Info: React.FC<IconProps>;
  export const Layers: React.FC<IconProps>;
  export const LineChart: React.FC<IconProps>;
  export const Loader2: React.FC<IconProps>;
  export const Menu: React.FC<IconProps>;
  export const Moon: React.FC<IconProps>;
  export const MoreHorizontal: React.FC<IconProps>;
  export const MoreVertical: React.FC<IconProps>;
  export const PieChart: React.FC<IconProps>;
  export const Play: React.FC<IconProps>;
  export const Plus: React.FC<IconProps>;
  export const RefreshCw: React.FC<IconProps>;
  export const Search: React.FC<IconProps>;
  export const Settings: React.FC<IconProps>;
  export const Sun: React.FC<IconProps>;
  export const Target: React.FC<IconProps>;
  export const TrendingDown: React.FC<IconProps>;
  export const TrendingUp: React.FC<IconProps>;
  export const Upload: React.FC<IconProps>;
  export const User: React.FC<IconProps>;
  export const Users: React.FC<IconProps>;
  export const X: React.FC<IconProps>;
  export const XCircle: React.FC<IconProps>;
  export const Zap: React.FC<IconProps>;
}
